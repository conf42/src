# APIs are like teenagers - a stage-by-stage API security checklist

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/api-security-through-every-sdlc-stage

In short: Anirudha Karandikar at Conf42 DevSecOps 2024 on building API security into design, development, testing, release, operations and monitoring

"APIs are like teenagers. They need constant supervision or they will break the rules in ways you never imagined." That is how Anirudha Karandikar, a Principal Engineer at a Fortune 500 company with around 18 years in API management, opened his Conf42 DevSecOps 2024 talk, and the rest is the supervision plan: security practices for every stage of an API's life, from design through development, testing, release, operations and monitoring.

One note on scope: the abstract frames the session around generative AI for API governance, and the talk itself doesn't go there. What it delivers is a dense, well-ordered API security checklist, which is arguably more useful.

## Why start at design?

His numbers set the stakes. Over 80% of web traffic was expected to pass through APIs by 2025; 91% of organisations had an API security incident in the previous year; fixing a vulnerability in production costs 30 times more than in design; nearly 80% of API vulnerabilities come from misconfigurations or coding mistakes; and only 40% of organisations test APIs for vulnerabilities during development. APIs, he says, have taken over from web applications as the most targeted attack vector. The message: catch them early, catch them often.

## What belongs in the design review?

The longest section and the one to bookmark. Highlights:

- **AuthN and AuthZ** via OAuth, with identity providers such as Okta or Azure implementing it.
- **Classify every API** by data (restricted, confidential, internal, public) and as internal or public. Many breaches started with an internal API exposed to the internet with internal-grade guardrails.
- **Encrypt in transit beyond TLS.** HTTPS with TLS 1.2 is a given; he argues for explicit payload encryption too, hybrid or AES, and if performance rules out the whole payload, at least the sensitive attributes.
- **Return only what is needed**, mask anything sensitive you must log, and keep error messages generic while logging specifics securely.
- **Short-lived tokens** with a secure refresh. "Many attacks have happened due to the long lived tokens," Anirudha Karandikar said at Conf42 DevSecOps 2024.
- **Version APIs and retire old ones**, keeping track of which consumers use which version; outdated APIs left running are a classic back door.
- **Lock down private API docs** to authenticated users, since exposed documentation is a ready-made attack manual.
- **Cap request and response sizes**, against resource exhaustion attacks that wrap garbage in otherwise valid requests.

Plus rate limiting, input validation and least privilege, which he treats as table stakes.

## And after the design?

**Development**: reserve sprint capacity for library and framework upgrades; automate dependency updates with Renovate (Log4j is the cautionary tale); keep secrets in HashiCorp Vault or AWS Secrets Manager and stop them reaching Git with ggshield; run static and dynamic analysis in CI; make peer reviews look at security too, ideally against a checklist tailored to your codebase. His infrastructure-as-code example is a good one: set up an S3 bucket by hand across ten environments and one of them will miss an access policy. SonarQube in CI and SonarLint or Checkmarx in the IDE shift feedback left.

**Testing**: SAST, DAST, container image scanning (base images carry vulnerabilities too), performance tests that check what leaks when timeouts grow or backends stall, and negative access tests plus penetration tests as a major chunk of the test plan.

**Release**: canary deployments to limit the blast radius of a bad build, and automated security sanity tests on every deployment.

**Operations**: a WAF against SQL injection and XSS, bot detection that tells your own bots from crawlers, and an API gateway doing five jobs - access policy, request translation, routing, rate limiting and throttling, and schema compliance that rejects malformed requests before they reach the backend. A SIEM such as Splunk, IBM QRadar or Microsoft Sentinel correlates events across the mesh of services.

**Monitoring**: RED metrics (rate, errors, duration), regular checks of security headers and access controls at the gateway, sampled tracing with Jaeger or AppDynamics as an x-ray of the system, and monitoring dashboards open to developers, not just ops.

## Who should watch

API owners, backend leads and platform teams who want a single checklist to run a new API against, or to audit an old one. Security specialists will know every item; the value is in having all of them in order on one page.

## Related Conf42 talks

- Pavan Vovveti on [API security in modern enterprise platforms](https://www.conf42.com/Incident_Management_2024_Pavan_Vovveti_32_api_security_enterprise) at Conf42 Incident Management 2024.
- Dewan Ahmed on [securing repositories with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret), also at Conf42 DevSecOps 2024.
- Nikhil Bharadwaj Ramashasthri (Turo) on [API-first development](https://www.conf42.com/DevSecOps_2024_Nikhil_Bharadwaj_Ramashasthri_api_development_scalable), also at Conf42 DevSecOps 2024.

[Watch Anirudha Karandikar's talk](https://www.conf42.com/DevSecOps_2024_Anirudha_Karandikar_api_security)

[Watch the talk on YouTube](https://youtu.be/JFmwafZWm8Q).

## Watch the talk

[API Security in DevSecOps: Built-In, Not Bolted On](https://www.conf42.com/DevSecOps_2024_Anirudha_Karandikar_api_security) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
