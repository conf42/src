# Single sign-on that is secure, fast and invisible to users

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/designing-secure-fast-single-sign-on

In short: Rinku Mohan of bettercoach at Conf42 Chaos Engineering 2025 on OAuth 2.0 vs SAML, token risks, SSO performance and bridging legacy apps.

Single sign-on concentrates every login into one place, which is great for users and great for attackers. At Conf42 Chaos Engineering 2025, [Rinku Mohan](https://www.conf42.com/Chaos_Engineering_2025_Rinku_Mohan_signon_design_implementation), Senior Software Engineer at bettercoach, laid out how to design SSO that balances three things at once: security, performance and user experience. Drop any one, he argued, and adoption falls while risk climbs.

It's a compact talk, a solid primer for engineers who are about to own an identity integration and want the trade-offs in one place.

## Two protocols, two jobs

Mohan starts with the protocols. OAuth 2.0 is the token-based framework behind "log in with Google": the client app redirects to an authorization server, the user authenticates there, the app swaps an authorization code for an access token, and that token opens APIs on resource servers. The user never hands their password to the app.

SAML, the older XML-based standard, is the enterprise favourite. A service provider such as AWS or Salesforce sends the user to an identity provider (he names Okta and Azure), which issues a signed SAML assertion the service provider trusts. Log in once, reach everything. The rough rule from the talk: OAuth for cloud, mobile and API access; SAML where legacy enterprise apps live.

## Centralising auth centralises the blast radius

The risk section is the part worth rewinding. If the identity provider is compromised, every connected application is exposed, because whoever controls the IdP controls the front door to all of them. Tokens become high-value targets: a stolen access token opens sensitive resources, and replay attacks let an attacker reuse a valid token to hijack a session. Man-in-the-middle attacks on the token exchange round out the list.

His countermeasures are the ones every security review should check for:

- Short-lived access tokens, with refresh tokens to extend sessions, so a stolen token expires quickly.
- Multi-factor authentication (push, one-time password or biometric) so a stolen password isn't enough.
- Token scoping on least privilege: a token that reads user data should not be able to change system settings.
- Logging and monitoring of auth attempts, with blocking or step-up verification on odd patterns such as repeated failures or unusual locations.

For a chaos engineering crowd, there's an obvious experiment hiding in here: what happens to your fleet of apps when the IdP is slow or gone?

## Fast logins are a security feature

Mohan makes the case that performance belongs in the security conversation, because a slow, nagging login is what pushes users to work around SSO. His three levers: cache valid tokens so users don't re-authenticate for every system, load-balance identity providers so one busy server isn't a bottleneck, and validate tokens asynchronously so auth checks don't block API responses.

On the experience side, "A great SSO experience should feel invisible." That means one login per session, branded login pages that match the app so users trust where they are, and session persistence across services.

## Legacy apps get a translator, not a big bang

Plenty of enterprise software speaks neither OAuth 2.0 nor SAML. His answer is an SSO gateway that translates modern auth into whatever the old system understands, a gradual phase-in alongside existing logins, and backward-compatibility testing before a full rollout. He ends with the direction of travel: zero trust with continuous authentication, AI-assisted anomaly detection on login patterns, and decentralised identity.

## Who should watch

Backend and platform engineers starting an SSO project, or inheriting one. It's an overview, not a protocol deep-end: no code, no token-validation internals. Identity specialists will know the material; everyone else gets a tidy checklist.

## Related Conf42 talks

- [Identity Federation: Enhancing Digital Security and Efficiency Through Single Sign-On in DevSecOps](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) by Mahesh Vankayala at Conf42 DevSecOps 2024.
- [Secretless Multi-Cloud Authentication with Workload Identity for DevSecOps Pipelines](https://www.conf42.com/DevSecOps_2026_Venkata_Velavarthipati_workloadidentity_oidc_secretless) by Venkata Velavarthipati at Conf42 DevSecOps 2026, the same token thinking applied to machines.

[Watch Rinku Mohan's talk](https://www.conf42.com/Chaos_Engineering_2025_Rinku_Mohan_signon_design_implementation) or the [YouTube recording](https://youtu.be/cJBVLUoesVM).

## Watch the talk

[Mastering Seamless Single Sign-On: Design, Challenges, and Implementation](https://www.conf42.com/Chaos_Engineering_2025_Rinku_Mohan_signon_design_implementation) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
