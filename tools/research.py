#!/usr/bin/env python3
"""research — small, generic web research CLI.

No OpenAI API key, no gpt-researcher library, no vendor-specific runtime.

Flow:
    Tavily search (credits capped + cached)
      -> dedupe / triage by snippet
      -> top pages fetched as clean markdown (r.jina.ai)
      -> compact evidence pack (JSON)
      -> optional: one call to an LLM CLI writes the report

No Claude-only logic: the default run makes ZERO LLM calls. The optional
`--report` step shells out to `$RESEARCH_LLM_CLI -p PROMPT`; the default for
that env var is `claude` on PATH but any CLI with the
same interface works. No OpenAI API, no paid Anthropic API.

Keys are read from the environment and NEVER printed.

Usage:
    research "question"                       # evidence pack only
    research "question" --report              # + one LLM-written report
    research "question" --budget deep --out runs/foo
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TAVILY_URL = "https://api.tavily.com/search"
CACHE = Path.home() / ".cache" / "research"

# search_depth: basic = 1 credit, advanced = 2 credits.
BUDGETS = {
    "quick":    {"searches": 3,  "advanced": 0, "fetch": 3, "credits": 3},
    "standard": {"searches": 8,  "advanced": 1, "fetch": 5, "credits": 10},
    "deep":     {"searches": 14, "advanced": 3, "fetch": 8, "credits": 20},
}


def _key() -> str:
    key = os.environ.get("TAVILY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("TAVILY_API_KEY not set. Use WebSearch/WebFetch instead, or export the key.")
    return key


def _post(url: str, body: dict, timeout: int = 40) -> dict:
    # Key goes in the Authorization header (never the body), so a proxy can inject it too.
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {_key()}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def _get_text(url: str, limit: int = 6000, timeout: int = 30) -> str:
    """Clean markdown via Jina reader; fall back to the raw URL."""
    for candidate in (f"https://r.jina.ai/{url}", url):
        try:
            req = urllib.request.Request(
                candidate, headers={"User-Agent": "Mozilla/5.0 research-cli"}
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                text = r.read().decode("utf-8", "replace")
            text = re.sub(r"\n{3,}", "\n\n", text).strip()
            if len(text) > 200:
                return text[:limit]
        except Exception:
            continue
    return ""


def _plan_queries(question: str, n: int) -> list[str]:
    """Cheap, deterministic expansion tuned for system-design research. No LLM call."""
    base = question.strip().rstrip("?.")
    variants = [
        base,
        f"{base} architecture",
        f"{base} engineering blog",
        f"{base} how we built",
        f"{base} vector database OR postgres OR redis",
        f"{base} agent tools MCP function calling",
        f"{base} evaluation guardrails",
        f"{base} LLM gateway model routing",
        f"{base} conference talk OR podcast",
        f"{base} case study",
        f"{base} open source github",
        f"{base} latency cost scale",
        f"{base} lessons learned",
        f"{base} 2026",
    ]
    return variants[:n]


def _cache_path(question: str, budget: str, domains: str, days: int) -> Path:
    raw = f"{question}|{budget}|{domains}|{days}"
    return CACHE / (hashlib.sha256(raw.encode()).hexdigest()[:20] + ".json")


def _load_cache(path: Path, ttl_days: int = 7) -> dict | None:
    try:
        data = json.loads(path.read_text())
        age = time.time() - data.get("cached_at", 0)
        if age < ttl_days * 86400:
            return data
    except Exception:
        pass
    return None


def search_all(question: str, budget: str, domains: str, days: int) -> tuple[dict, int]:
    cfg = BUDGETS[budget]
    cp = _cache_path(question, budget, domains, days)
    cached = _load_cache(cp)
    if cached:
        return cached, 0

    queries = _plan_queries(question, cfg["searches"])
    seen: set[str] = set()
    results: list[dict] = []
    credits = 0
    for i, q in enumerate(queries):
        depth = "advanced" if i < cfg["advanced"] else "basic"
        body = {
            "query": q,
            "search_depth": depth,
            "max_results": 6,
            "include_answer": False,
            "include_raw_content": False,
        }
        if domains:
            body["include_domains"] = [d.strip() for d in domains.split(",") if d.strip()]
        if days:
            body.update({"topic": "news", "days": days})
        try:
            payload = _post(TAVILY_URL, body)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:200]
            raise RuntimeError(f"Tavily HTTP {exc.code}: {detail}") from exc
        credits += 2 if depth == "advanced" else 1
        for r in payload.get("results") or []:
            url = (r.get("url") or "").split("?")[0]
            if not url or url in seen:
                continue
            seen.add(url)
            results.append({
                "title": (r.get("title") or "")[:200],
                "url": url,
                "snippet": (r.get("content") or "")[:700],
                "score": r.get("score", 0),
                "query": q,
            })

    data = {
        "query": question,
        "budget": budget,
        "searches": len(queries),
        "results": results,
        "credits_est": credits,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
    }
    CACHE.mkdir(parents=True, exist_ok=True)
    cp.write_text(json.dumps(data, indent=2))
    data["cached_at"] = time.time()
    cp.write_text(json.dumps(data, indent=2))
    return data, credits


def build_evidence(question: str, budget: str, domains: str, days: int) -> dict:
    data, credits = search_all(question, budget, domains, days)
    cfg = BUDGETS[budget]
    picked = sorted(data["results"], key=lambda r: r.get("score", 0), reverse=True)[:cfg["fetch"]]
    pages = []
    for r in picked:
        text = _get_text(r["url"])
        pages.append({
            "title": r["title"], "url": r["url"],
            "snippet": r["snippet"], "text": text,
        })
    return {
        "query": question,
        "budget": budget,
        "credits_est": credits,
        "source_count": len(data["results"]),
        "pages": pages,
        "all_urls": [r["url"] for r in data["results"]],
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }


def _default_llm_cli() -> str:
    from shutil import which
    return which("claude") or ""


def synthesize(evidence: dict, model: str) -> str:
    """Exactly ONE LLM CLI call. The cheap work already happened in Tavily."""
    explicit = bool(os.environ.get("RESEARCH_LLM_CLI"))
    cli = os.environ.get("RESEARCH_LLM_CLI") or _default_llm_cli()
    if not cli:
        raise RuntimeError("RESEARCH_LLM_CLI not set and no CLI found")
    lines = [f"Research question: {evidence['query']}", "", "Evidence:"]
    for i, p in enumerate(evidence["pages"], 1):
        lines += [f"[{i}] {p['title']} — {p['url']}",
                  (p["text"] or p["snippet"])[:3000], ""]
    prompt = (
        "Write a concise, evidence-based research report in Markdown from the "
        "material below. Cite sources as [n] inline and add a Sources section with "
        "the URLs. If two sources disagree, say so explicitly instead of picking "
        "one. Do not invent facts that are not in the evidence.\n\n"
        + "\n".join(lines)
    )
    cmd = [cli, "-p", prompt]
    if not explicit:
        # The bundled Claude CLI accepts these; a user-supplied CLI does not.
        cmd += ["--model", model]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    if out.returncode != 0 or not out.stdout.strip():
        raise RuntimeError((out.stderr or "LLM CLI returned no output").strip()[:400])
    return out.stdout.strip()


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="research")
    p.add_argument("query", help="research question")
    p.add_argument("--budget", choices=BUDGETS, default="standard")
    p.add_argument("--domains", default="", help="comma-separated include_domains")
    p.add_argument("--days", type=int, default=0, help="news recency window")
    p.add_argument("--out", type=Path, help="directory for evidence.json / report.md (default ./research/runs)")
    p.add_argument("--report", action="store_true", help="synthesize via one Claude call")
    p.add_argument("--model", default=os.environ.get("RESEARCH_MODEL") or "sonnet")
    p.add_argument("--quiet", action="store_true")
    args = p.parse_args(argv)

    def log(*a):
        if not args.quiet:
            print(*a, file=sys.stderr)

    try:
        log(f"research: {args.query!r} (budget={args.budget})")
        evidence = build_evidence(args.query, args.budget, args.domains, args.days)
        outdir = args.out or (Path.cwd() / "research" / "runs")
        outdir.mkdir(parents=True, exist_ok=True)
        ep = outdir / "evidence.json"
        ep.write_text(json.dumps(evidence, indent=2))
        log(f"research: {evidence['source_count']} sources, "
            f"~{evidence['credits_est']} Tavily credits, {len(evidence['pages'])} pages fetched")

        report = ""
        if args.report:
            report = synthesize(evidence, args.model)
            (outdir / "report.md").write_text(report + "\n")
            print(report)
        else:
            # Default: compact evidence summary — the calling agent writes the
            # report itself, so no second Claude process / no extra quota hit.
            for i, page in enumerate(evidence["pages"], 1):
                print(f"[{i}] {page['title']} — {page['url']}\n{(page['snippet'] or page['text'])[:400]}\n")
        log(f"research: wrote {ep}")
        return 0
    except Exception as exc:
        print(f"research: FAILED — {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
