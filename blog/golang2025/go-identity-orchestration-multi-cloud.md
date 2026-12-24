# Identity orchestration in Go across 30-plus clouds

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/go-identity-orchestration-multi-cloud

In short: Aditi Mallesh of Microsoft at Conf42 Golang 2025 on a four-stage Go identity service with zero trust, goroutine-heavy policy checks and an identity query DSL.

When an enterprise runs workloads on several clouds plus its own data centres, every environment ships its own idea of who a user is. At Conf42 Golang 2025, Aditi Mallesh of Microsoft showed how her team rebuilt identity orchestration as a set of Go microservices: one pipeline that authenticates and authorises every request, fast enough that security stops being the excuse for a slow page.

It's a short talk (around fifteen minutes) and an architecture overview rather than a code session, so it works best as a map you can check your own design against.

## The problem is inconsistency, not missing features

Aditi's starting point is that multi-cloud organisations rarely lack security controls. They have too many, each with a different authentication mechanism and a different policy language. The result is gaps between environments, performance bottlenecks where the systems meet, and resource overhead from running all of it. Traditional fixes, in her framing, make you trade security against speed against operating cost.

## Four stages, every request, zero trust

The system splits identity into four components: request ingestion, policy resolution, token management and access enforcement. Every request goes through the full chain, so there's no trusted inside network. Separating the stages means each can scale and change on its own; her best-practice list adds that keeping policy rules apart from enforcement lets you change rules without redeploying the enforcement points.

That last design choice is the one worth stealing. If a policy tweak needs a redeploy of every gateway, people stop tweaking policy.

## Goroutines do the heavy lifting

Go earns its place through concurrency. The authorisation service evaluates thousands of policy decisions in parallel on goroutines and channels instead of OS threads. The team added a custom scheduler to manage goroutine lifecycles and avoid leaks, plus purpose-built synchronisation primitives to cut lock contention on the hot path.

Policies are written in an identity query language, a domain-specific language whose parser and matcher are tuned for fast, parallel access decisions. It plugs into the usual cloud-native kit: Open Policy Agent, Kubernetes operators and a service mesh. Each service exposes Prometheus metrics and shuts down gracefully so rolling updates don't drop requests mid-decision.

## The numbers she reports

Aditi claims 300% faster policy resolution than the previous approach, sub-millisecond responses under peak load, and lower resource use, validated in production on millions of authentication requests a day. The case study is a global financial institution with more than 30 separate cloud environments: after a 12-week rollout, she reports 99.9997% availability, 72% fewer security incidents and 65% lower identity infrastructure cost. The talk doesn't show the benchmark setup, so read these as the team's results rather than something you can reproduce from the slides.

## Practices that travel

The closing advice is good Go hygiene in any domain:

- Profile before you optimise.
- Design for distributed workloads from day one.
- Prefer channels to locks for coordinating goroutines.
- Thread `context` through everything, so cancellation propagates and shutdowns don't leak goroutines.
- Test security as rigorously as features.

She mentions an open-source implementation and documentation, though the talk itself doesn't name the repository.

## Who should watch

Platform and security engineers consolidating authentication across clouds, and Go developers who want to see concurrency patterns applied to policy evaluation. If you want line-by-line code, this isn't that talk; if you are drawing the boxes for an identity layer, it's a useful fifteen minutes.

## Related Conf42 talks

- [Vivek Koodakkara Shanmughan on scaling identity with Keycloak in a regional hub model](https://www.conf42.com/Kube_Native_2025_Vivek_Koodakkara_Shanmughan_identity_keycloak_deployment), the off-the-shelf route to the same goal.
- [Mohammad Shahbaz Alam on securing Go APIs with decentralised identity tokens](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization).
- [Naveen Kumar Birru on implementing zero trust at enterprise scale](https://www.conf42.com/Machine_Learning_2025_Naveen_Kumar_Birru_zero_trust_enterprise).

[Watch Aditi Mallesh's talk](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices)

[Watch the talk on YouTube](https://youtu.be/NkVnghYhp_Q).

## Watch the talk

[Go-Powered Identity Orchestration: Building High-Performance Security Microservices for Multi-Cloud Environments](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
