# Chatbot end-to-end: memory, session, agents (simple)

> **Status: UNVERIFIED.** General knowledge, not yet checked against public sources.
> Only the three company facts in section 8 come from research. Verify per docs/next-steps.md step 1.

## 1. Poori kahani ek nazar mein
**LLM ko kuch yaad nahi rehta.** Har call par woh naya hota hai.
Memory LLM ke andar nahi hoti. Memory **backend ka kaam** hai: purani baatein save karo,
aur har naye message ke saath LLM ko wapas padha do.

5 hisse:
1. **Frontend**: app ya website.
2. **Backend API**: request leta hai, login check karta hai.
3. **Agent / chat service**: manager. Prompt banata hai, tools chalata hai.
4. **LLM**: jawab likhta hai.
5. **Storage**: Redis, Database, Vector DB.

## 2. Kaun kisse baat karta hai
```mermaid
flowchart TD
  F[Frontend: app / web] <--> A[Backend API: token, conversation_id]
  A <--> G[Agent / chat service]
  G <--> L[LLM]
  G <--> T[Tools / APIs]
  G <--> S[(Storage: Redis, Database, Vector DB)]
```
- Frontend kabhi seedha LLM ko call nahi karta. Beech mein backend hota hai (API key, memory, security wahin).
- Jawab token-by-token stream hota hai (SSE ya WebSocket).

## 3. Ek message ka safar
1. App bhejti hai: `token + conversation_id + text`.
2. Backend token check karta hai.
3. Agent DB se purani chat nikalta hai.
4. Prompt banta hai: instructions + preferences + relevant long-term yaadein + recent chat + naya message.
5. LLM jawab deta hai, ya kehta hai "tool chalao".
6. Agent tool chalata hai, result LLM ko deta hai.
7. Final jawab stream hota hai.
8. Naya message aur jawab DB mein save. Zaroorat ho to memory update.

Step 4 hi "memory" hai: sahi cheez sahi waqt par prompt mein daalna.

## 4. Session
Do alag cheezein:
- **Login session**: token (cookie ya JWT). Expire hota hai.
- **Conversation**: `conversation_id`, DB mein bana. Har message ke saath jaata hai.

Server stateless hota hai. State Redis (fast, active chat) aur Postgres (permanent) mein.

## 5. Short-term memory
Isi chat ke recent messages, har call par prompt mein. Context window limited hai, to:
- aakhri N messages rakho, ya
- purane ka summary banao, summary + recent bhejo, ya
- token budget se bharo.

## 6. Long-term memory aur preferences
Chats ke beech yaad rehne wali baatein.
- **Preferences** (language, tone): normal DB table. Seedha padho.
- **Facts / yaadein**: vector DB mein embeddings ke saath, semantic search se nikalo.
- **Summaries**: DB mein.

Banti kaise hain: chat ke baad background job LLM se kaam ki baatein nikalwati hai, save karti hai.
Padhi kab jaati hain: har naye message par top few relevant yaadein.
Privacy: user dekh aur delete kar sake.

## 7. Agle din
LLM ko kal ki baat yaad nahi. Hum DB se load karte hain:
token valid, `conversation_id` se history DB se screen par, prompt mein summary + recent messages +
preferences + relevant yaadein. Nayi chat mein bhi long-term memory mil jaati hai.
**Continuity = ID + DB + sahi cheezein prompt mein.**

## 8. Single vs multi-agent
- **Single**: ek LLM loop, ek memory. Simple, sasta. Yahin se shuru karo.
- **Multi**: router + specialists (billing, refund, FAQ), kabhi supervisor. Zyada calls, zyada latency.
- Memory: shared thread state, har agent ka apna scratchpad, long-term user level par common, handoff mein context.

Verified (research/topics/customer-support-agents.md):
- Klarna: LangGraph multi-agent graph. [confirmed]
- Decagon: supervisor model watches live chats. [confirmed]
- Sierra: roughly 10 to 15 model calls per turn. [reported]
