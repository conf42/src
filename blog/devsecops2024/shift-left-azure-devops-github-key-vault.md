# DevOps is 60% culture, so security has to ride along at every step

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/shift-left-azure-devops-github-key-vault

In short: Peter De Tender (Microsoft) at Conf42 DevSecOps 2024 on shifting security left in Azure DevOps and GitHub, from branch policies to Key Vault

A learner once screen-recorded one of Peter De Tender's DevOps workshops, spotted the Azure DevOps personal access token he created on screen, and pushed it to their own GitHub repo. GitHub flagged it within minutes. At Conf42 DevSecOps 2024, De Tender, Azure Technical Trainer at Microsoft, uses stories like that to walk through shifting security left across the whole DevOps cycle, with demos in Azure DevOps, GitHub, Azure Key Vault and Microsoft Defender for Cloud.

It is a Microsoft-stack talk by design, but most of the advice ports to any platform.

## What does he mean by DevOps?

He gives the Microsoft definition (the union of people, process and products to deliver value continuously to end users) and then his own: integrating the culture of delivering value to the end user, relying on team collaboration and workload automation. The split matters to him. Peter De Tender said at Conf42 DevSecOps 2024: "DevOps is 60 percent related to the culture." The other 40% is tooling, and teams that install every tool without collaborating are, in his words, not really doing DevOps.

His cycle is develop, validate, package, run and operate. DevSecOps keeps the same cycle and squeezes security into every stage, instead of the traditional pattern of securing only the runtime, which is where attacks land and where fixing them is slowest and most expensive. Shifting left, for him, does not mean only at the start: security comes back at every step.

## What changes at each stage?

- **Develop**: threat modelling, linting and code scanning, credentials kept out of source code, and peer review.
- **Validate**: code analysis again, secret management, pull requests with required approvals, unit tests and container vulnerability scanning.
- **Package and release**: secure infrastructure as code (Bicep, ARM, Terraform, CloudFormation), container scanning and release quality gates.
- **Run and operate**: role-based access control on the platform, secrets in Key Vault rather than app settings, and a security posture view with Defender for Cloud, plus a SIEM such as Microsoft Sentinel for incidents.

## What do the demos cover?

**Permissions and repos.** Azure DevOps projects have their own permission model, so a project manager sees boards without code access. He prefers a multi-repo layout, with application code in one repository and the ARM-to-Bicep infrastructure in another, so a web developer gets access to the app repo and never sees the infrastructure, and vice versa.

**Branch policies.** Editing `main` directly works and is exactly the problem. Branch policies require a minimum number of reviewers, from a named group, before a pull request can merge.

**Scanning.** An Azure DevOps pipeline with a scanning task reports outdated packages and known vulnerabilities. The Visual Studio Marketplace lists third-party options; he names Aqua, Snyk and the built-in scanner, and later Sonar in the build with SonarCloud results checked again as a pre-deployment quality gate. On GitHub, code scanning is built in for public and private repos, and Dependabot can open the version bump that fixes a vulnerable dependency.

**Secret scanning.** That is where the leaked-token story fits. GitHub recognised the token as belonging to an Azure DevOps organisation and notified him, and he stresses this came from GitHub's standard secret detection, not his Microsoft badge.

**Key Vault.** Pipeline variable groups can encrypt secrets, or link to Key Vault, with a catch: enabling the link clears the existing variables, so you need a separate library for Key Vault secrets. For apps, he shows the progression from secrets in code, to secrets in Azure app settings, to app settings that only reference a Key Vault secret, with access policies giving the function app get rights only. Key rotation, manual or scripted through Azure Automation, closes the loop, because the app points at the Key Vault object rather than its content.

**Defender for Cloud.** Even the free tier gives a secure score and recommendations: scan this container image, disable public access on this storage account. Its DevOps security view pulls in the state of Azure DevOps and GitHub repos, so the security team sees the same Dependabot and CodeQL findings the developers do.

## Who should watch?

Teams on Azure DevOps or GitHub who want a tour of what is already in the box before buying more tools, and trainers looking for a sensible order to teach DevSecOps in. At about 45 minutes, most of it demos, it rewards watching with a browser tab open on your own project.

## Related Conf42 talks

- Dwayne McDaniel on [stopping secret commits with git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks) at Conf42 DevSecOps 2022.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.
- Dewan Ahmed on [securing repos with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret) at Conf42 DevSecOps 2024.

[Watch Peter De Tender's talk](https://www.conf42.com/DevSecOps_2024_Peter_De_Tender_devsecops_applications_shifting)

[Watch the talk on YouTube](https://youtu.be/pH2x4IlISSo).

## Watch the talk

[DevSecOps as an approach to building and deploying secure applications by “shifting left”](https://www.conf42.com/DevSecOps_2024_Peter_De_Tender_devsecops_applications_shifting) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
