# Free SAST in your IDE and CI with Horusec, live

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/devsecops2021/senhasegura-horusec-sast-in-your-ide

In short: Filipi Pires (Senhasegura) at Conf42 DevSecOps 2021 demos Horusec, an open source SAST tool, in VS Code, the CLI and its web manager.

Static analysis is easier to adopt when it runs where the developer already is. At Conf42 DevSecOps 2021, Filipi Pires, Security Researcher at Senhasegura, walked through Horusec, an open source SAST tool, running it from a VS Code extension, from the CLI, and against a self-hosted web manager, with the demo done live and the rough edges left in.

Senhasegura is a Privileged Access Management (PAM) vendor, but the talk is about a developer tool, not about PAM.

## SAST, DAST, IAST, RASP: what's what

Filipi starts by getting the room onto the same page. SAST is static analysis, a white-box look at the code. DAST is black-box: you scan a published URL or a running container. IAST combines both approaches with someone driving interactively. RASP works inside the running application and is more a security tool than a testing tool. The rest of the talk is SAST.

## What Horusec covers

Horusec is open source and maintained by Zup Innovation, a Brazilian company. Filipi highlights three things:

- It is not tied to one language: Python, Ruby, Perl, Kotlin, JavaScript, Java and Go sample projects, plus infrastructure such as Terraform and Kubernetes manifests.
- Besides static analysis it checks for leaked credentials, private keys and hard-coded passwords, and audits third-party dependencies.
- It runs locally, in an IDE extension (VS Code at the time; he points to the repository for requests for other editors), or in CI/CD: GitHub Actions, AWS CodeBuild, CircleCI, Jenkins, Azure DevOps and GitLab CI, with a Docker image available.

## What does a finding look like?

In the VS Code demo, a scan of a sample folder returned four vulnerabilities. Hovering over one in the JavaScript code showed which engine flagged it and why: insecure random number generation, with a CWE reference (Common Weakness Enumeration) to read up on. Another finding was an OS command injection candidate in the same project, and a third, from the Go engine (gosec), was a weak cryptography primitive. Filipi's point is that Horusec behaves almost like a framework, wrapping several engines and showing the exact line to fix.

## The web manager and the live demo

The second half installs the Horusec web application with Docker Compose in a VM, live. It adds multi-tenancy, workspaces and repositories, access control, tokens, and a dashboard that splits vulnerabilities by team, language and severity, with a manager's view and states such as risk accepted and false positive. The CLI sends scan results there with `horusec start -a` and a token.

It did not all work. After the scan reported one high vulnerability, the dashboard did not receive it, and Filipi found an API error in the logs and put it down to blocks in his environment. If you plan to try the web manager, that's a useful warning that it is a proof of concept (he stresses the default credentials are "only for POC"), not a hardened deployment.

## Who should watch

Developers and AppSec engineers who want a free first SAST step to try on a laptop, and teams that want one dashboard of findings across squads. It is a tour of a tool, not a comparison of SAST products and not a security programme design.

Related Conf42 talks: [Container Scanning: Run Fast and Stay Safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) by Rob Richardson (Cyral), [Going Beyond Metadata: Why We Need to Think of Adopting Static Analysis in Dependency Tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools) by Joseph Hejderup (Endor Labs), and [Understanding SAST Foundations with Open-Source Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep) by Safeer C M (MoEngage).

[Watch Filipi Pires' talk](https://www.conf42.com/DevSecOps_2021_Filipi_Pires_identification_of_vulnerabilities_in_your_project) from [Conf42 DevSecOps 2021](https://www.conf42.com/devsecops2021).

## From Senhasegura

Filipi introduces himself as a security researcher at Senhasegura, a global Privileged Access Management company, and as an advocate of the Hacking Is Not A Crime project.

- Senhasegura: [senhasegura.com](https://senhasegura.com/)

[Watch the talk on YouTube](https://youtu.be/L_CYYeSTXbg).

## Watch the talk

[Improve the identification of vulnerabilities in your project with just few commands](https://www.conf42.com/DevSecOps_2021_Filipi_Pires_identification_of_vulnerabilities_in_your_project) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
