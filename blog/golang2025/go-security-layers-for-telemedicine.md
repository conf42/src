# Five security layers for a Go telemedicine platform

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/go-security-layers-for-telemedicine

In short: Smita Verma of Adobe at Conf42 Golang 2025 on a defence-in-depth model for telemedicine apps in Go: TLS 1.3, AES-256, MFA, JWT, zero trust.

A video consultation is a stream of the most private data a person has, travelling over networks nobody in the call controls. At Conf42 Golang 2025, Smita Verma, a senior product manager for security and compliance at Adobe, laid out how she would build a telemedicine platform in Go: five stacked security layers, Go's standard library doing the cryptography, and microservices to keep a breach in one corner from becoming a breach everywhere.

She comes at it from both sides of the table. Before product management she spent six years as a developer in security, legal and banking software, and the talk reads like someone who has had to explain HIPAA to engineers and goroutines to compliance officers.

## The threat model is the network you don't own

Smita frames the problem around telemedicine's growth after COVID-19: patient data now crosses many networks, some of them hostile, and attackers have noticed. Her list of hard problems is practical. Data in transit. Authentication that's strong without making a doctor fight a login screen between patients. HIPAA and GDPR. And the third-party integrations (cloud services, payment gateways, electronic health records) that each add an attack vector you didn't write.

## Why she reaches for Go

Her case for Go is about removing whole categories of risk. Memory safety closes off the buffer-overflow class of exploits. Goroutines let one service hold thousands of concurrent patient sessions without a thread-per-connection bill. And the standard library ships the crypto, so you can do strong encryption without pulling in third-party packages, each of which is one more thing to audit.

That last point is the underrated one. In a regulated system, every dependency is a supply-chain question somebody has to answer in writing.

## Defence in depth, layer by layer

The core of the talk is a five-layer model:

- **Application:** input validation, context-aware output encoding, OWASP guidance against SQL injection and cross-site scripting.
- **Data:** AES-256 at rest, TLS 1.3 in transit.
- **Access:** granular role-based permissions plus multi-factor authentication.
- **Network:** mutual TLS, zero-trust segmentation, next-generation firewalls.
- **Infrastructure:** hardened cloud configuration, immutable infrastructure, continuous monitoring.

On authentication she maps four mechanisms onto Go: MFA wired through the `context` package, JWTs signed with the native crypto libraries, lightweight session tracking with strict expiry, and SSO federation over OAuth, OpenID and SAML. Key management goes to hardware security modules, so keys can be rotated and recovered without a migration project.

## Microservices as blast-radius control

Smita's argument for microservices is security-first rather than velocity-first. Isolated services mean a compromised one doesn't hand over the rest. Security-critical components scale on their own. Patches ship to one service without downtime, which matters when the alternative is postponing a fix until nobody is mid-consultation. And telemetry collected per service makes detection sharper.

She backs this with figures for incident reductions, compliance timelines and three anonymised case studies (a hospital network, a virtual-care startup, a health insurer). The talk doesn't name its sources or the organisations, so treat the numbers as the speaker's framing and the architecture as the takeaway.

## A roadmap you could put in a ticket

The closing section is the most reusable: assess, design, prototype a proof-of-concept microservice, pen-test and harden, then roll out progressively with automated scanning and live threat detection. Nothing exotic, which is the point; regulated systems reward boring sequences.

## Who should watch

Go developers who have just joined a healthcare or other regulated team and need the security vocabulary fast, and architects writing the security section of a design doc. It's an overview rather than a code walkthrough, so if you want `crypto/tls` config snippets you'll be writing them yourself afterwards.

## Related Conf42 talks

- [Senthil Raja Chermapandian on patterns for encrypting data at rest](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) in cloud-native applications, a closer look at the data layer.
- [Venugopal Reddy Depa on API-led healthcare interoperability with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability), the integration side of the same problem.
- [Sreenivasul Reddy Meegada on voice biometrics in healthcare](https://www.conf42.com/Incident_Management_2025_Sreenivasul_Reddy_Meegada_healthcare_biometrics_security), another take on authenticating people who just want to see a doctor.

[Watch Smita Verma's talk](https://www.conf42.com/Golang_2025_Smita_Verma_telemedicine_security_resilience)

[Watch the talk on YouTube](https://youtu.be/Dun4JaOBM94).

## Watch the talk

[Go Secure: Building Resilient Telemedicine Platforms with Military-Grade Protection](https://www.conf42.com/Golang_2025_Smita_Verma_telemedicine_security_resilience) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
