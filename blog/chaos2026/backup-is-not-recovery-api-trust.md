# Restoring from backup can restore the breach: rebuilding API trust

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/backup-is-not-recovery-api-trust

In short: Praveen Kumar Gopalakrishnan (Salesforce) at Conf42 Chaos Engineering 2026 on a five-step recovery that rebuilds API trust before traffic returns.

After a dead server, restoring the last known good state is usually right. After a cyber incident it can bring back the exact weakness the attacker used. At Conf42 Chaos Engineering 2026, Praveen Kumar Gopalakrishnan, a senior technical architect at Salesforce, lays out a five-step way to use the recovery window to rebuild trust in your APIs, and finishes with a chaos experiment that proves the old credential is really dead.

Everything runs through one illustrative payment-platform incident. It is a framework talk built on NIST publications, not a war story, and Praveen presents it as a practical way to connect those documents.

## Why is a backup not a recovery?

A failed deployment doesn't change who can reach your APIs. A compromise might: a long-lived service credential, a service account with too much permission, or a network path trusted only because it sat inside the environment. A backup can preserve all of it, so the data is back and the trust problem remains. "A restore is not automatically a recovery," Praveen said at Conf42 Chaos Engineering 2026.

He anchors the approach in NIST 800-207 (zero trust architecture), 207A (identity and policy enforcement for cloud-native services), 184 (cybersecurity event recovery) and 61 (incident response). His contribution is the glue for APIs: what to map, what to revoke, where to enforce, and how to know it's safe to restore.

## The five steps

1. **Map the blast radius.** For each service relationship, ask what the identity can do, how important the service is, how close it is to the compromised environment, how it authenticates, what data it touches, whether hidden trust paths exist, and how often the relationship changes. In the example, the payment API reaches the ledger, customer profile, fraud scoring and notifications. The ledger write path is the immediate worry, notifications a lower one. The first graph can be provisional, assembled from gateway and network logs, config, IAM records and the people who know the system.
2. **Contain the identity.** Rotating a secret isn't enough, because an attacker may already hold a token, a live session, or access to whatever distributes the replacement. Stop new credentials, invalidate sessions and refresh tokens, then deal with issued tokens: introspection allows central revocation, while stateless signed tokens may need a deny list, a credential version check or very short validity plus gateway enforcement. Check every gateway and cache that could still accept the old token, review the ledger calls, then issue a narrower identity.
3. **Put identity and policy in the request path.** A workload proves its identity, asks for a token meant only for the ledger API with a limited permission such as posting an entry, and the ledger's enforcement point checks issuer, workload, audience, action and validity. That beats trusting a request because it came from the internal network.
4. **Degrade gracefully instead of all-or-nothing.** Between allow and deny sit restrict, read-only, step-up proof, quarantine of a single instance. Block a suspicious payment but keep safe status checks running.
5. **Modernise in risk order.** Don't rewrite everything mid-incident. Start with what was directly exposed (the payment API and ledger write path), then broad permissions and sensitive data (customer profile, fraud scoring), then long-lived credentials, and leave low-privilege internal services for later. Protect legacy APIs with a gateway meanwhile, with redundant enforcement points, no way around it, and a decided answer for when the policy engine is down (how long a cached decision lives, what emergency access exists).

## How do you know it's getting safer?

Praveen's measures include trust paths removed from the graph, the time until every affected enforcement point rejects the compromised identity, the share of calls using scoped short-lived credentials, and coverage of the high-risk API surface by policy and logging. Each request should leave evidence: caller identity, decision, policy version and a trace ID. Without it, he says, you're guessing.

## The chaos experiment

Before normal traffic returns, run it in an isolated environment. The hypothesis: revoking the payment API's production identity closes the ledger path at every enforcement point while safe status reads stay available. Disable the test identity, replay a token issued before revocation, and watch gateways, caches, policy decisions, ledger writes, read availability and audit events. Pass only if the old token is rejected within the agreed target, no route bypasses the gateway, and the read path works. Repeat with the policy decision point unavailable to test the cache and fail-safe behaviour.

## Who should watch

Security-minded platform and API owners who have a disaster-recovery plan but not a compromise-recovery plan. It is framework-level with no live demo, and the examples are illustrative, so bring your own dependency graph. The line to take away is his closing one: "Don't just restore what broke."

Related Conf42 talks: [A Timeout Is Not a Failed Action: Chaos Testing AI Agent Tool Calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg of Intuit, and [Surviving a 300% Flash Crowd](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) by Amit Singh Negi of T-Mobile, both at the same event.

[Watch Praveen Kumar Gopalakrishnan's talk](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/vTkEjgTsDwE).

## Watch the talk

[Your Backup Is Not Your Recovery: Rebuilding API Trust Without Rebuilding the Breach](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
