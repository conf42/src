# One login for your bank, your hospital and your university

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/one-identity-across-banks-and-hospitals

In short: Mahesh Vankayala (Oracle) at Conf42 DevSecOps 2024 on identity federation across industries, built on extended OAuth 2.0 and OpenID Connect

The average user juggles about 100 passwords, and most of the security industry's problems start right there. At Conf42 DevSecOps 2024, Mahesh Vankayala, Principal Software Engineer at Oracle, proposes identity federation across whole industries: one identity that a bank, a hospital and a university all trust, built by extending OAuth 2.0 and OpenID Connect rather than inventing a new protocol.

It is a design proposal with economic projections, not a walkthrough of a running system. The interesting part is the shape of the framework, and the four pieces he says it needs.

## How bad is the password problem, really?

Vankayala opens with the numbers. 66% of people reuse passwords. 61% of data breaches involve compromised credentials, with phishing and other human error a large contributor. 55% of consumers have abandoned an online purchase because they forgot a password. And on the business side, financial institutions could save up to $1 billion a year with streamlined identity verification.

None of that is new to anyone who has run a support desk. What he adds is the argument that single sign-on inside one company is the solved case; the unsolved one is a person moving between institutions that each run their own onboarding, their own checks and their own password reset flow.

## What does federation across institutions need?

His definition: a shared identity model that lets a single identity be used across multiple institutions, such as banks or healthcare providers. He breaks it into four key concepts:

- **Single sign-on**: authenticate once, reach many services.
- **Standardised identity attributes**: each industry agrees which attributes it needs. For banking that means name and financial history; for healthcare, medical history.
- **Consent management**: the user decides what is shared with whom, which is also how you stay compliant.
- **An industry-specific trust framework**: the rules and standards for joining, so participants can trust each other's assertions.

The consent piece is what separates this from a big shared login database. Mahesh Vankayala said at Conf42 DevSecOps 2024 that consent management "empowers users to control over data sharing ensuring compliance".

## Which standards does it build on?

The technical section is short and sensible: don't invent, extend. He says to "extend the OAuth 2. 0 and OpenID Connect to create a robust framework", with four components:

- **Extended OAuth 2.0 scopes** that carry industry-specific permissions.
- **Federated identity providers**: each institution acts as both an identity provider and a service provider.
- **An attribute exchange protocol** that shares user attributes with encryption and digital signatures.
- **A federation registry**: a central list of participating institutions, for transparency and security.

If you have wired up OIDC between a few internal apps, you already know the hard part is not the protocol. It is the registry and the trust framework, which is to say governance, and he puts them on the list for that reason.

## What does he claim it is worth?

Here the talk switches to projections, and they are big. Up to 3 to 13% GDP growth by 2030 for countries that implement it. A 50% cut in password-related support incidents, and 80% less onboarding time in banking. In banking, shared identity verification could cut identity fraud by 90%, saving about $7 billion. Healthcare could save $30 billion a year through interoperable patient records and see 20% fewer hospital readmissions. In education, transcript verification could be 90% faster and adult learner enrolment 25% higher. Treat these as industry estimates; the talk does not say where each one comes from.

## What stands in the way?

He is clear-eyed about the risks. Regulations differ by industry and non-compliance is expensive. A centralised identity system is an attractive target, so it needs strong security, with biometric and multi-factor authentication on his list. Privacy has to be designed in, not bolted on. And none of it works unless industry players agree on interoperable standards, which is the slowest part of any federation.

## Who should watch?

Identity and security engineers who want a compact model of cross-organisation federation, and architects in banking, healthcare or education weighing up a shared identity scheme. If you want to see a token exchange in a terminal, this is not that talk; it is the whiteboard version.

## Related Conf42 talks

- Vivek Koodakkara Shanmughan on [deploying identity with Keycloak](https://www.conf42.com/Kube_Native_2025_Vivek_Koodakkara_Shanmughan_identity_keycloak_deployment) at Conf42 Kube Native 2025.
- Ammar Khan on [zero trust security](https://www.conf42.com/JavaScript_2024_Ammar_Khan_zero_trust_security) at Conf42 JavaScript 2024.
- Graziano Casto on [policy-as-code RBAC](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) at Conf42 DevSecOps 2024.

[Watch Mahesh Vankayala's talk](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security)

[Watch the talk on YouTube](https://youtu.be/hk3MWTMEb6E).

## Watch the talk

[Identity Federation: Enhancing Digital Security and Efficiency Through Single Sign-On in DevSecOps](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
