# API security is a lifecycle problem, from token server to version sunset

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/im2024/api-security-starts-at-the-token-server

In short: Pavan Vovveti at Conf42 Incident Management 2024 on securing enterprise APIs across their lifecycle, from OAuth 2.0 tokens to N-1 versioning

Every new API version you ship is a new door, and the old ones rarely get bricked up. At Conf42 Incident Management 2024, Pavan Vovveti, who has spent over 15 years in application development and 10 of them focused on security, gives a tour of enterprise API security that treats it as a lifecycle concern: designed in, tested in the pipeline, watched in production and retired on schedule.

It is a broad overview rather than a hands-on session, so set expectations accordingly: a good refresher for teams putting an API programme on a security footing, less so for someone who already runs an API gateway with mTLS everywhere.

## Which problems does he start with?

Four challenges frame the talk: authentication and authorisation (is this the user we registered, and may they see this data?), encryption in transit against man-in-the-middle interception, rate limiting, and versioning.

Rate limiting gets a practical spin: pick a budget per API from business needs, say 50 or 100 requests per second, and a sudden jump past it is your signal that something abusive, maybe a DDoS, is going on. Versioning is the underrated one. As a product grows, features spread across v1, v2 and v3, and each live version widens the attack surface. His pattern is to fold features into the newest version, deprecate the oldest and only ever run N and N-1, giving consumers a window to migrate.

## What does good practice look like?

The best-practice list is the familiar quartet: OAuth 2.0, TLS, an API gateway and regular audits. The details are where it gets useful.

- **Short-lived tokens.** Clients hit a token server before any API call and get a token that expires quickly, one minute or even 30 seconds depending on policy, and is destroyed when the operation completes.
- **TLS 1.2 at minimum,** with the industry moving to 1.3, and mutual TLS for system-to-system calls.
- **The gateway as a mask.** Beyond rate limits and policy, the gateway hides where the backend actually runs, so a public URL does not tell an attacker whether the service lives in AWS, Azure or elsewhere.
- **Logging hygiene.** Decide what goes to the log servers, mask sensitive fields and set levels per environment.

## Where does security fit in the pipeline?

He argues security has moved from a non-functional requirement bolted on at the end to a design-time concern. In CI/CD that means scanning for secrets and hard-coded passwords before a build ever reaches dev or QA, running security test suites against endpoints and token configuration, and adding static and dynamic scans before promotion. Tools named include OWASP ZAP and fuzzers, GitLab Duo, AWS WAF against SQL injection and XSS, and API management platforms that enforce shared policies across the estate.

## How does zero trust apply to APIs?

His example is a three-tier chain: front end, API gateway, then API 1 calling API 2 calling API 3, which calls third parties. Each hop should verify the token, signed with a private key and checked with the public one, so an attacker who gets inside the network still cannot ride the chain. Pavan Vovveti said at Conf42 Incident Management 2024: "layer to layer security is very important."

He also suggests a cheap trick for code review: paste an API class into an LLM and ask it for a security analysis of the token handling and authorisation logic.

## What do the case studies show?

A large financial services company that combined OAuth 2.0, a central API gateway, TLS everywhere and continuous monitoring saw a 70% reduction in API-related security incidents over two years. The counterexample is a social media platform that exposed millions of user records through an unsecured endpoint with no proper authentication; his read is that authorisation checks, endpoint reviews, rate limiting and IP filtering would each have shrunk the blast radius. Both cases are presented anonymously.

## Who should watch

Developers and architects new to API security, and platform teams writing their first API standards. Pair it with something more hands-on if you want implementation detail.

## Related Conf42 talks

- Anirudha Karandikar on [API security](https://www.conf42.com/DevSecOps_2024_Anirudha_Karandikar_api_security) at Conf42 DevSecOps 2024.
- Roman Rastiehaiev's [comparison of API gateways](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison) at Conf42 Cloud Native 2025.
- Rob Quiros on [false positives and architecture](https://www.conf42.com/Incident_Management_2024_Rob_Quiros_39_architecture_false_positives), also at Conf42 Incident Management 2024.

[Watch Pavan Vovveti's talk](https://www.conf42.com/Incident_Management_2024_Pavan_Vovveti_32_api_security_enterprise)

[Watch the talk on YouTube](https://youtu.be/qZilbNCoKbg).

## Watch the talk

[Enhancing API Security in Modern Enterprise Platforms: Strategies, Challenges, and Future Trends](https://www.conf42.com/Incident_Management_2024_Pavan_Vovveti_32_api_security_enterprise) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
