# Before you move to the cloud, assume your network is hostile

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/assume-your-network-is-hostile

In short: Vandana Verma (IBM) at Conf42 Cloud Native 2021 on secure architecture reviews, threat modelling and shared responsibility before a cloud move

A pen test tells you whether the front door is locked. It does not tell you whether the house was designed with a door at all. At Conf42 Cloud Native 2021, [Vandana Verma](https://www.conf42.com/Cloud_Native_2021_Vandana_Verma_secure_architecture), Security Architect at IBM and a member of the OWASP global board of directors, made the case for a secure architecture review as the first step of any cloud move, and for starting that review from one uncomfortable premise.

Vandana Verma said at Conf42 Cloud Native 2021: "the first thing that we have to understand that our network is hostile, completely hostile, before even moving to the cloud."

## Why bother with a review when you already pen test?

Her framing is the pandemic rush of 2020 and 2021: organisations that were still planning a cloud migration suddenly found themselves on one. Lift and shift was the default, and she is blunt about legacy applications copied into containers without changes. They carry their overhead with them, plus new budget and support questions.

The numbers she cites are from the IBM and Ponemon research of the time: security breaches up 11% since 2018 and 67% since 2014, an attack every 39 seconds on average, and an average of 206 days to identify a breach in 2019. A regular pen test gives some assurance, she argues, but it does not look at the overall architecture design, and that is where an open bucket or database credentials committed to a public repo come from. Her point on the second one: change the password all you like, the code that was public stays cached.

## What does the review actually cover?

The methodology is a sequence rather than a checklist:

- **Data flow diagrams** first, to map the high-level cloud architecture and draw the trust boundaries.
- **Threat modelling** on top of them. She names STRIDE, PASTA and Trike, and says she has been working with STRIDE a lot. The tooling matters less than you think: "the tool is less important than the data recorded."
- **A risk-based plan** for what moves, what gets protected and where it lands.
- **Gap analysis** for visibility into your own environment, because many teams moving to the cloud do not know what they run today.

And for the threat modelling sessions themselves, her preference is refreshingly low-tech: "Whiteboarding is my favorite."

## The tenant analogy for shared responsibility

The shared responsibility model gets the most airtime. Her analogy: moving to the cloud is like renting out a house. The tenant calls you when something breaks, but you still own the house, so read the agreement, and get lawyers or auditors who understand its language. Whatever the service model, IaaS, PaaS or serverless, the data is always yours to protect, and so is your application code and its repositories.

Concrete items she lists for the plan: boundary protection and a WAF for internal applications too (HR tools and learning portals get attacked as well), MFA for everyone rather than only privileged users, least privilege, encryption at rest and in transit with proper key management, and audit logging with a decided retention and protection story. She also asks about the right to audit your provider, which many providers answer with their own reports instead.

On credentials she tells a story from an older project where developers were working with the cloud root credentials. Her summary of why that keeps security people awake: "cloud is like, if I get your credentials, especially root credentials, I can own your network."

## Who should watch

Architects and engineering leads planning a migration, or living with one that happened in a hurry. This is a methodology and checklist talk, not a tool demo, and it closes with a nudge toward zero trust and a cloud access security broker (CASB) at the cloud edge for shadow IT and SaaS monitoring.

## Related Conf42 talks

- Ashish Rajan on [what cloud security assessments look like in practice](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021), at the same event.
- Josh Stella on [cloud security and IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam).
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.

[Watch Vandana Verma's talk](https://www.conf42.com/Cloud_Native_2021_Vandana_Verma_secure_architecture)

[Watch the talk on YouTube](https://youtu.be/7qNlwtiY43I).

## Watch the talk

[Journey towards Secure Architecture in the Cloud](https://www.conf42.com/Cloud_Native_2021_Vandana_Verma_secure_architecture) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
