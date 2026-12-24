# One identity, many providers, and fewer than a hundred passwords

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/identity-federation-beyond-passwords

In short: Mahesh Vankayala (Oracle) at Conf42 Internet of Things (IoT) 2024 on industry-wide identity federation built on SSO and extended OAuth 2.0 scopes

The average user juggles about a hundred passwords, and 61% of data breaches involve credentials. Mahesh Vankayala of Oracle opened his Conf42 Internet of Things (IoT) 2024 talk with those figures and proposed the fix: identity federation across a whole industry, where a person verified once can move between banks, hospitals or universities, and the devices that serve them, without starting from scratch each time.

It is a short proposal talk: a model, its technical building blocks, the sectors that would gain, and the obstacles.

## What is broken today?

Vankayala lists four problems. Password fatigue, with users reusing and weakening passwords. Security, with credentials in 61% of breaches and the human element in 85% of those. User experience, with 55% of consumers abandoning online purchases over password issues. And onboarding, where every provider repeats the same identity checks and pays for it.

## The model in four steps

His identity federation model has four parts:

1. **Single sign-on** across providers in an industry.
2. **Standardised identity attributes**, the verified, industry-specific information everyone agrees on.
3. **Consent management**, so the user controls what is shared and for what.
4. **An industry trust framework** with the rules and standards for taking part.

## How would you build it?

The technical layer reuses existing standards rather than inventing new ones. Extend OAuth 2.0 with industry-specific scopes for fine-grained access control. Federate the identity providers so each institution acts as both identity provider and service provider. Define an attribute exchange protocol to share user attributes securely between members. And run a federation registry, a central record of participating institutions and their metadata.

"we need to have a federation registry A centralized place where the registration for participating institutions And metadata are maintained," Mahesh Vankayala said at Conf42 Internet of Things (IoT) 2024.

## Who gains, by his figures?

The sector examples carry the talk's numbers, which come from industry estimates rather than a deployment he ran:

- **Banking**: onboarding time down 80%, cross-selling opportunities up 30%, customer retention up 25%, and identity fraud down by up to 90%.
- **Healthcare**: interoperable health IT could save the US healthcare system 30 billion dollars a year; shared, verified patient information could cut readmissions by 20% and save up to 30 minutes of administration per patient encounter.
- **Education**: transcript verification time down 90%, adult learner enrolment up 25%, and hiring times down 40% when credentials can be shared securely with employers.

## What stands in the way?

Regulation first: implementations must satisfy sector rules and data protection law, and he points to GDPR fines totalling 1.3 billion euros in 2021, a sevenfold rise on the year before. Security second, with 45% of organisations reporting more cyber attacks in the previous 12 months, so MFA and biometrics are table stakes. Privacy third, with 43% of respondents very or extremely concerned.

His remedies: align with regulations at a global level, since connected devices cross borders; privacy by design with granular consent; industry collaboration on interoperable standards; and education so organisations actually adopt them.

## Who should watch

Identity and security architects thinking about cross-organisation SSO, and IoT teams who need devices and users to authenticate across partners. The IoT angle is light; this is mostly an identity talk with an industry-consortium shape.

## Related Conf42 talks

- Mahesh Vankayala on [identity federation and single sign-on in DevSecOps](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) at Conf42 DevSecOps 2024.
- Aditi Mallesh on [identity orchestration microservices in Go](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices) at Conf42 Golang 2025.
- Neetu Gangwani on [blockchain and federated learning for IoT privacy](https://www.conf42.com/Internet_of_Things_IoT_2024_Neetu_Gangwani_security_blockchain), also at Conf42 Internet of Things (IoT) 2024.

[Watch Mahesh Vankayala's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Mahesh_Vankayala_identity_federation)

[Watch the talk on YouTube](https://youtu.be/m22xoA_O9Ho).

## Watch the talk

[Identity Federation in IoT: Securing Seamless Digital Identities Across Connected Ecosystems](https://www.conf42.com/Internet_of_Things_IoT_2024_Mahesh_Vankayala_identity_federation) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
