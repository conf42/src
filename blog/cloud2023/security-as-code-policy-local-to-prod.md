# Exploits arrive in 30 days, fixes in 246. Security as code closes the gap

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/security-as-code-policy-local-to-prod

In short: Christoph Hartmann (Mondoo) at Conf42 Cloud Native 2023 on security as code: one policy checked from the IDE through CI/CD to production

Most security tooling only notices a public bucket once it's public. At Conf42 Cloud Native 2023, [Christoph Hartmann](https://www.conf42.com/Cloud_Native_2023_Christoph_Hartmann_security_as_code), Co-Founder and CTO of Mondoo and co-creator of InSpec, argued that security as code should do for security what Terraform did for infrastructure: one policy, written once, that checks the Terraform file in your IDE, the pipeline in CI and the live AWS account in production.

It's a vendor talk that ends in Mondoo's open-source cnspec, but most of it is the case for why the current split between platform and security teams keeps failing, and that part is worth hearing whatever tools you use.

## Who is he, and why policy as code?

Hartmann started at Deutsche Telekom, securing critical infrastructure across Europe through automation that people told him wouldn't work. That became the DevSec Project and InSpec, an early policy-as-code engine started around 2014-15 to turn long, boring PDF requirements into automated checks. His company, Vulcano Security, was acquired by Chef Software, where he was Director of Engineering and InSpec was sold to Fortune 500 companies and the Department of Defense.

## Why do fixes lose the race?

His numbers paint the gap. CVE publications grow about 20% year over year, with over 25,000 in the last year alone. Around 25% of CVEs have known exploits; per his slides, 14% of exploits appear before the patch, 23% in the first week after the CVE and 50% in the first month. Against that, NTT Application Security puts the average time to fix a high-severity vulnerability at about 246 days.

Meanwhile ransomware is a business, with sales quotas, playbooks, customer support and affiliate programs. In an independent survey of 1,100 IT and security professionals, Hartmann said 80% had been ransomware victims and more than 60% paid. And Microsoft's Cyber Signals report attributes 80% of attacks to outdated software and misconfiguration, which is to say, avoidable ones.

## Two teams, two ends of the pipeline

The structural problem is where each team looks. Developers and platform engineers live in local development, Git and CI; security teams watch production, where the attack surface is. Take a storage bucket that mustn't be public. Security checks the setting in AWS, Google Cloud or Azure and files a ticket. Platform engineers think in Terraform and want to be told what to change in HCL, not which dashboard toggle is wrong.

So, he said, "we have to deploy a vulnerable software in order to detect the vulnerable software so that we can essentially fix the vulnerable software, which is not making any sense." Hartmann is careful to blame the tooling, not the people: when the tools don't fit together, each side goes to management to complain about the other.

## What security as code needs

He defines it as integrating security controls and practices into the software development process through code and automation, and lists four ingredients: static and dynamic testing of Terraform and Kubernetes manifests, package vulnerability management for containers at build and at runtime, continuous testing of running systems such as AWS and Microsoft 365, and secure coding practices like input validation and proper review.

Every phase needs checking, not just the first. A supply chain attack can change something after it looked fine in Git, so "correct in Git" doesn't mean correct in production. And a container that passed CI picks up new CVEs a week after deployment.

His four tests for tooling: access (developers and security engineers use the same tools), coverage (build and runtime, or you rebuild the silos), automation (security fits the pipeline you have) and extensibility (an open-source foundation, not hard-coded rules).

## What it looks like in cnspec

The demo turns the bucket rule into a single policy with variants per technology. Against AWS, it checks that S3 buckets have block public ACLs and block public policy enabled. Against Terraform, the same GraphQL-based query language finds the public access block resources and checks those arguments are true, so the problem shows up in the IDE before anyone runs apply. The policy is one shared rule; the variant that runs depends on what you point it at. That's the alignment he's after: exceptions get agreed once, in code, rather than negotiated per tool.

Mondoo publishes hundreds of policies with thousands of checks in its open-source registry and on GitHub, alongside cnquery query packs for asset inventory and incident response.

## Who should watch

Security engineers whose findings keep bouncing off platform teams, and platform engineers who want security feedback before the deploy, not after. The first half is useful even if you never touch cnspec.

## Related Conf42 talks

- Ben Rockwood, also of Mondoo, on [cloud native posture management with cnquery and cnspec](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management) at the same event.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments) at Conf42 DevSecOps 2022.
- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.

[Watch the talk on YouTube](https://youtu.be/KkbWQKzc2Xw).

## Watch the talk

[How to implement Security as Code?](https://www.conf42.com/Cloud_Native_2023_Christoph_Hartmann_security_as_code) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
