# Sub-50ms authentication with edge proxies and stateless JWTs

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/sub-50ms-auth-edge-jwt-gaming

In short: Aditi Mallesh at Conf42 SRE 2025 on an IAM design for gaming and betting platforms that keeps login under 50ms with edge proxies and short-lived JWTs.

When a bet window closes in seconds, a slow login is lost revenue. At Conf42 Site Reliability Engineering (SRE) 2025, Aditi Mallesh presented an identity and access management architecture for online gaming and betting that keeps authentication under 50 milliseconds globally, built from edge-deployed identity proxies and stateless, short-lived JWTs that need no database lookup.

The premise is blunt: past roughly 100 ms of authentication time, she says, transaction completion drops sharply, and players in time-sensitive games notice every pause. So the design treats auth latency as a product metric, not a security tax.

## Move identity to the edge, take the database out

Two decisions do most of the work. First, identity proxies sit close to players, which in her numbers cut network transmission time by an average of 65 ms across markets. Second, tokens are short-lived JWTs signed with ES256, validated statelessly at the edge, so thousands of transactions per second need zero database lookups. The headline benchmark: 32 ms average response time globally for the edge JWT path, which she reports as three to seven times faster than the traditional approaches they compared against.

## The hard part is revocation

Anyone who has shipped JWTs knows the catch: you can't take a signed token back. Her answer is the standard one done properly. Tokens live five minutes, refresh silently in the background, and a distributed block list handles the compromised ones. The other two challenges she names are just as familiar to anyone running multi-region auth: keeping policy consistent across regions (centralised policy management with atomic, versioned updates pushed to edge nodes over a resilient messaging layer) and varying KYC rules per jurisdiction (region-specific compliance modules with local data residency, kept out of the core login flow).

## Keep the slow stuff off the critical path

The pattern repeats through the talk. Fraud detection runs on streaming behavioural data (interaction patterns, device fingerprints, transaction velocity) so legitimate users don't wait for it. KYC and trust scoring are offloaded rather than blocking login. WebAuthn and FIDO2 replace passwords with device biometrics and security keys, which removes friction and, she argues, closes the door on credential stuffing.

She shares outcome figures from the rollout, including a 92% drop in authentication-related support tickets, 43% lower infrastructure cost and a 67% reduction in account takeover attempts. These are the speaker's reported results; the talk doesn't name the platform or show the measurement setup, so treat them as directional.

## Who should watch

Engineers who own login for latency-sensitive products (gaming, betting, trading, checkout) and want a compact checklist of trade-offs. It's a short architecture overview rather than a code walkthrough. Her advice on rollout is sensible: pilot in your highest-value region, nail core auth speed first, and add biometrics and behavioural analysis later.

## Related Conf42 talks

- [Aditi Mallesh on Go-powered identity orchestration](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices), her follow-up on security microservices for multi-cloud.
- [Mahesh Vankayala on identity federation and single sign-on](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) at Conf42 DevSecOps 2024.
- [Surendra Lakkaraju on real-time ML risk scoring for fraud prevention](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication), the fraud side of the same login.

[Watch Aditi Mallesh's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Aditi_Mallesh_zero_fifty_engineering)

[Watch the talk on YouTube](https://youtu.be/TJzUenrmk6c).

## Watch the talk

[Zero to Fifty: Engineering Sub-50ms IAM Architecture for High-Stakes Gaming Platforms](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Aditi_Mallesh_zero_fifty_engineering) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
