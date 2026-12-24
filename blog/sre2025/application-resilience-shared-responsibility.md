# Application resilience is everyone's job, not one team's

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/application-resilience-shared-responsibility

In short: Veliswa Boya of AWS at Conf42 SRE 2025 on breaking silos so resilience and innovation coexist, plus the CI/CD, IaC and telemetry practices behind it.

The question Veliswa Boya keeps getting after her continuous resilience talks is whether resilience slows down innovation. At Conf42 Site Reliability Engineering (SRE) 2025, the AWS Senior Developer Advocate answered it with an organisational claim: resilience and innovation coexist when resilience stops being one person's or one team's job and becomes a shared responsibility.

This is a culture-first talk, and a good primer. If you came for chaos experiments or failover diagrams, this isn't that talk; if you are the person trying to convince a siloed org to change, it gives you a clear structure and a reading list.

## Start from failure, not robustness

Veliswa recaps continuous resilience as a move away from robustness-centric thinking: accept that applications will fail at some point and build the capabilities to cope when they do. That acceptance is what makes the rest of the talk necessary, because coping with failure needs people who talk to each other.

## Silos are where not-my-job comes from

Her diagnosis of siloed development is familiar: roles that rarely interact, slower delivery, and conflicts that surface as *that is not my job*. Code quality alone doesn't make an application resilient; performance efficiency, security and functional suitability matter just as much, and splitting them across separate roles pulls teams straight back into silos. She paraphrases Eric Madar writing for DevOps.com: team members are equally responsible for resilience, and outdated structures put it on a single person, team or role. Organising around products rather than projects is her lever for fixing that.

She leans on Emily Freeman's *DevOps for Dummies* for the culture side (trust, collaboration, continuous improvement) and asks two pointed questions: is diversity of thought encouraged, and can team members make decisions without asking management every time?

## The technical scaffolding for shared ownership

Culture needs tooling to stick, and the second half maps it out:

- **Distributed architectures**: drawing on *Fundamentals of Software Architecture*, she contrasts a monolith's single deployment unit with microservices, so teams can own components independently.
- **Continuous integration and delivery**: GitHub Actions to build and test every pull request, framed by AWS's introductory DevOps white paper.
- **Infrastructure as code**: Terraform for provisioning across clouds.
- **Monitoring and logging**: OpenTelemetry to collect and export metrics, logs and traces.
- **Security as a cross-cutting concern**: protected pipelines, proper access controls, and the OWASP Top 10 as a cultural baseline.

Collaboration tools get a mention too: GitHub for reviews and pull request notifications, Trello boards so nobody has to ask what's in progress.

## Who should watch

Engineering managers, team leads and developers early in a DevOps or SRE transition. Experienced SREs will know the practices; the value is in the framing, which works well as something to send to the people who still think resilience belongs to ops. She closes with three questions worth asking your own org: do you still have siloed functions, are you moving away from them, and have you finished?

## Related Conf42 talks

- [Joey Parsons on organizational chaos and recipes for service ownership](https://www.conf42.com/Chaos_Engineering_2021_Joey_Parsons_service_ownership_organizational_chaos).
- [Cristina Buenahora Bustamante on building a culture of reliability and ownership](https://www.conf42.com/Site_Reliability_Engineering_2021_Cristina_Buenahora_Bustamante_evangelizing_culture_ownership).
- [Tomasz Manugiewicz on trust-driven development](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice), a DevOps transformation in practice.

[Watch Veliswa Boya's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Veliswa_Boya_application_resilience_whose)

[Watch the talk on YouTube](https://youtu.be/LhjRCaQAVJc).

## Watch the talk

[Application Resilience - Whose Job Is It Anyway?](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Veliswa_Boya_application_resilience_whose) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
