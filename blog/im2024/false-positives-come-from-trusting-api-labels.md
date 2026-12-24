# Your false positives start with trusting the label on the API

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/false-positives-come-from-trusting-api-labels

In short: Rob Quiros (Caber Systems) at Conf42 Incident Management 2024 on tracing data lineage through API payloads to make access control deterministic

A SOC that sees 95 false alarms out of every 100 is not doing detection, it is doing triage for a living. At Conf42 Incident Management 2024, Rob Quiros, CEO and co-founder of Caber Systems, argues the root cause is architectural: we guard the APIs and hope that tells us something about the data inside them. His fix is to identify the data itself, byte sequence by byte sequence, so that a breach shows up as a plain authorization failure instead of a chain of indicators.

Fair warning on scope: this is a founder presenting the approach his company built. It is also one of the clearer explanations of why data-in-use access control is hard, and the first half stands on its own.

## Why are there so many false positives?

Quiros opens with the SANS 2023 incident response survey: a 95% false positive rate, up 20% since 2019, while teams still missed about a fifth of real incidents. Companies collectively spend around $60 billion on tools that raise indicators of compromise, and an indicator is not a compromise. A real incident is a hit to the confidentiality, integrity or availability of data, so why not watch the data directly?

Because, he says, we only can at rest. On a storage system, data, owner and permissions sit together. The moment an API copies that data into a service, the ownership and permissions stay behind. From then on we control access to the API and treat it as a proxy for the data.

His metaphor is a bag labelled sand. The gateway checks the label; nobody checks the bag. "There's no correlation between API parameters and what the data is inside, who owns that data, and who can access it," Quiros said at Conf42 Incident Management 2024. His verdict on zero trust network access: "It's infinite trust zero access, because that's what we're doing." DLP gets no better marks: it tells you a payload looks like PII, never whether it is your PII or mine.

## Three problems that make this hard

He names three, and they are worth stealing for any architecture review:

1. **APIs don't carry permissions.** Data gets copied service to service and its ownership is dropped on the first hop.
2. **Service accounts hide the end user.** The front end authenticates the user, then calls the back end with its own broad credentials. Storage never learns who will finally see the data: the confused deputy problem.
3. **APIs move chunks, not objects.** The same byte sequence lives in many documents with different policies, so you cannot tell from the bytes which policy applies.

Generative AI gets all three at once. Documents go into a vector database without their permissions, chunks from different owners get mixed into one RAG response, and even copying permissions fails because a deduplicated chunk ends up carrying the policy of whichever document it was seen in last.

## eDRM, BeyondProd, or lineage tracing?

Quiros compares three architectures. Enterprise digital rights management encrypts per object, which works until a service extracts a chunk and every chunk needs its own re-encryption and key distribution. Google's BeyondProd plus Zanzibar passes data permissions down and user credentials up through every microservice, so each hop can authorise. It is the right design, he says, but it meant re-engineering Google's services, and most enterprises running hundreds of open source and third-party services cannot do that.

Caber's option is data lineage tracing without code changes. It runs content-defined chunking over API payloads in a time window, finds payloads and stored objects that share chunks, and builds a map of which sequence came from which source. Time-series analysis, event ordering and pruning of impossible paths narrow that map down to the sequences whose permissions are known. It needs two or more observation points, since one place alone tells you only what data looks like.

## What did the demo show?

An alert: user Bob accessed data owned by Amy, matched on 7 byte sequences out of about 10,000 in her document. The call graph then showed the path: Amy uploads through a Nextcloud-style service into an S3 bucket, another service extracts text and writes it into a shared bucket, and Bob sees a preview. Every step was individually authorised. End to end, it was a leak, and the graph points at the service to stop.

The second demo applies the same idea to RAG over Apple 10-Q filings, treating 2024 as material non-public information. Most of the text overlaps across years, so only the sequences unique to 2024 get redacted before they reach the LLM for an ordinary user, while the CFO gets the full answer.

He is upfront that this rests on hashes, so collisions are possible, at a probability he puts around 0.00001%, against 95% false positives today.

## Who should watch

Security engineers and incident responders drowning in alerts, and anyone building RAG over documents with real permissions. The framing of the three hard problems is useful on its own; the product half shows one way through them.

## Related Conf42 talks

- Graziano Casto on [a policy-as-code approach to RBAC authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.
- Sohan Maheshwar on [deterministic authorization for coding agents](https://www.conf42.com/Large_Language_Models_LLMs_2026_Sohan_Maheshwar_deterministic_authorization_agents) at Conf42 LLMs 2026.
- Samikya Reddy Balguri on [zero trust for incident management](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber), from the same event.

[Watch Rob Quiros's talk](https://www.conf42.com/Incident_Management_2024_Rob_Quiros_39_architecture_false_positives)

[Watch the talk on YouTube](https://youtu.be/ZwrruQfPM1s).

## Watch the talk

[A New Architecture to Free Incident Responders from False Positives](https://www.conf42.com/Incident_Management_2024_Rob_Quiros_39_architecture_false_positives) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
