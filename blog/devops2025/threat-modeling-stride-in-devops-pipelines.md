# Threat modeling for developers starts with three questions

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/threat-modeling-stride-in-devops-pipelines

In short: Krishna Chaitanya Rudraraju of Microsoft at Conf42 DevOps 2025 on fitting threat modeling and STRIDE into DevOps pipelines without slowing delivery.

Threat modeling has a reputation as a week-long workshop with a whiteboard and a security architect. At Conf42 DevOps 2025, [Krishna Chaitanya Rudraraju](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers), Senior Software Engineer at Microsoft, made the case that it belongs inside the normal DevOps loop instead: a repeating cycle, driven by three plain questions, with the mitigations wired into CI/CD.

It's a short, practical introduction aimed at developers. If you have never drawn a trust boundary, this is a good first talk; if you run a threat modeling program already, it will mostly confirm what you do.

## A cycle, not a document

Rudraraju describes threat modeling as a structured process that looks a lot like an agile iteration. Define the security requirements first: does the product need data encryption, or data kept in a particular region? Then diagram the system with its boundaries, meaning which components sit on the internet, which on-prem and which in the cloud. From the diagram, identify risks such as SQL injection or session hijacking. Pick mitigations, then test that the mitigations actually hold. Repeat as the system changes.

The engine of all this, he says, is asking the right questions. His three are worth pinning above the desk: what are we building, what can go wrong, and what are we going to do about it?

## STRIDE as a question generator

To make those questions concrete he leans on STRIDE, one letter at a time:

- **Spoofing**: are we using MFA, OAuth2?
- **Tampering**: can someone make unauthorised changes to persisted data?
- **Repudiation**: can a user deny a change they made, and what stops that?
- **Information disclosure**: can a user see data they shouldn't?
- **Denial of service**: are load balancers and cloud protections in place?
- **Elevation of privilege**: can anyone gain access they weren't given?

The framework is old, but presented this way it reads less like a compliance form and more like a code review checklist.

## Worked example: a small e-commerce app

The most useful part is a walk-through on a typical stack: React front end, Node.js back end, a database, and GitHub Actions for CI/CD. Spoofing shows up as fake tokens and session hijacking, mitigated with OAuth2. Tampering shows up as someone altering Docker images or deployed code, mitigated by signing both the code and the images. Denial of service shows up as API flooding against an internet-facing app, mitigated with rate limiting, throttling and autoscaling. Three letters, three concrete controls, all of which a team can verify in the pipeline.

## Tools, then habits

For modelling he points to the Microsoft Threat Modeling Tool, which visualises components, data flows and boundaries, and the open-source OWASP Threat Dragon. For mitigation he names code analysis tools such as Snyk and Checkmarx, plugged into both local and CI builds, or your own feeds built on open vulnerability data. For runtime, Azure Monitor and Microsoft Sentinel.

His best-practice list is short: collaborate with security researchers, automate wherever possible so new developers inherit the protections, update the model as new threats emerge, keep learning, and monitor. Above all, start small with the critical areas and widen the boundary as you succeed.

## Who should watch

Developers who've been told to "shift left" and want to know what that means on a Tuesday afternoon, and tech leads who want a lightweight way to start before buying anything.

## Related Conf42 talks

- [Darren Richardson on threat modelling in CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022
- [Jagdsh Chand on iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at Conf42 DevSecOps 2023
- [Deepu K Sasidharan on Kubernetes security from containers to clusters](https://www.conf42.com/DevSecOps_2024_Deepu_K_Sasidharan_kubernetes_security_containers) at Conf42 DevSecOps 2024

[Watch Krishna Chaitanya Rudraraju's talk](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers)

[Watch the talk on YouTube](https://youtu.be/am7Ca6YrFko).

## Watch the talk

[Threat Modeling in DevOps: A Practical Guide for Developers](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
