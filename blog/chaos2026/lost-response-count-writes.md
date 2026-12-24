# Inject a lost response, then count the writes

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/lost-response-count-writes

In short: Hanif Karimi at Conf42 Chaos Engineering 2026 on why a lost acknowledgment is not a failed write, and how to count the effects of a retry

The store commits the write, the acknowledgment never arrives, the caller retries. How many writes does the store record? At Conf42 Chaos Engineering 2026, software architect [Hanif Karimi](https://www.conf42.com/Chaos_Engineering_2026_Hanif_Karimi_response_writes_inject) answers with a small local Python simulation and six repeatable cases. Short version: without a contract behind the retry, two.

## Is a failed response a failed operation?

No, and that is the whole talk. Karimi puts it plainly: "a failed response is not a failed operation." Picture a checkout app calling an order service. The customer taps pay, the order service saves it, and the confirmation vanishes on the way back. From the caller's side there are three possibilities (never arrived, arrived and failed, arrived and succeeded) and the caller cannot tell them apart. The store can.

He opens with some history to show the problem is not new: the Two Generals problem from the 1970s, the idempotent methods defined in the HTTP RFCs, the retry guidance in RFC 9110, and the Idempotency-Key header, which is still an internet draft. His conclusion: "the core problem is about fifty years old," and the tooling is still settling, so test the behavior instead of assuming it.

## What do the six cases show?

The simulated store is an in-memory class with a version, a list of writes and a dictionary of idempotency keys. A lost-response flag makes it commit first and then hide the result, which is the fault injector. Then:

- **Case 1, blind retry.** The reply is lost, the caller sends the same request again. One intended change, two writes.
- **Case 2, same fault, key-based retry.** Under an assumed durable idempotency contract the store recognises the key and returns the same result. The first outcome was unknown, the retry came back committed, one write.
- **Case 3, same key, different payload.** The simulated store rejects it with a key conflict and the count stays at one. A real service might instead replay the old result or write again, and Karimi's point is that you should know which.
- **Case 4, stale version precondition.** The second attempt expects version one but the store is already at version two, so nothing is written. HTTP allows a 412 or a 200 here, depending on your design.
- **Case 5, payload changed after approval.** The approved value is 10, the attempted one is 99. The check catches the mismatch before the store is called, zero writes. He is careful to call it boundary control, not a security control.
- **Case 6, attempt log versus authoritative state.** No retry at all, just a lost acknowledgment. The log says an attempt was recorded, the store says one effect at version two. In his words: "An attempt is not an effect." And the rule that follows: "Count the effects, not the attempts."

He also ties it to agents: an agent calls a tool, the reply is lost, the agent retries, same problem.

## Which parts of the contract are you only assuming?

The demo works because the author wrote the code so that five things are true. In your service each one is a question: is the key durable and for how long, does it cover the whole payload, is it written atomically with the effect, is it checked before the version, and what happens when the payload changes under the same key?

Karimi's other useful move is the grading. Mark every cell of your fault matrix as documented, tested, assumed or unknown. And keep the unknown honest: unknown needs "a name, a place, an owner", and the only way out of it is an authoritative read of the system of record. The caller's own log and timeouts are useful but not independent evidence. As he says, "Unknown is perfectly good grade. It's much better than a confident guess."

## Who should watch it?

Anyone who owns a write path that gets retried: payment and order services, queue consumers, and teams wiring LLM agents to tools with side effects. It is an instructional simulation, as the abstract says, not a chaos experiment against a deployed system, and Karimi lists the limits himself: no concurrency, no real service, no rates. What you get is a template for your own fault matrix and the takeaway he closes on: "A lost response is not evidence that no write happened."

Pick one critical write path, fill in the matrix, drop one reply somewhere safe, and count the writes.

[Watch the talk on YouTube](https://youtu.be/ycOKiA8TmH0).

## Watch the talk

[Inject a Lost Response, Then Count the Writes](https://www.conf42.com/Chaos_Engineering_2026_Hanif_Karimi_response_writes_inject) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
