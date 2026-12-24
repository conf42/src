# The box that runs your Terraform is the juiciest target in the account

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/iac-security-runner-is-the-target

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 DevSecOps 2023 on IaC security, from insecure template defaults to poisoned pipelines

Infrastructure as code makes your cloud reproducible, and that includes reproducing a mistake in every environment at once. At Conf42 DevSecOps 2023, [Joshua Arvin Lat](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices), CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of a book on building penetration testing labs in the cloud, runs through the IaC security practices that matter most, and keeps returning to one theme: the machine or pipeline that applies your templates usually holds the keys to everything.

## Why IaC changes the risk

He starts from the growth of a web app: front end, back end and database, then a CDN, load balancer, auto-scaling servers and firewalls bolted on. Templates turn that sprawl into text files, and one template plus different parameters gives you staging and production. Every resource should be tagged so you can count what exists, spot what is missing and see which resource needs which permissions, and each one gets its own scoped IAM role.

## Defaults rot

"The tricky part with using infrastructure as code is the templates and examples available online may already be outdated," Lat said at Conf42 DevSecOps 2023. Copy an old example, or ask a generative AI tool for one, and you may inherit insecure settings. The classic is an S3 bucket opened to the world holding a database dump. Cloud providers on AWS, Azure and GCP regularly change defaults to safer ones, and your templates will not pick that up by themselves, so read the announcements.

## How one admin role becomes a full compromise

The section worth the time is the attack chain. The shortcut many teams take: a server in a public subnet runs the IaC CLI with a super-admin IAM role, which is very convenient. Compromise that server and the attacker can do anything in the account. Running the tooling in containers is no fix if the containers have excessive permissions: "a lot of people think that using containers would be a silver bullet," and container escape gets the attacker onto the host. From there, IAM privilege escalation (creating new IAM resources to gain more access) leads to deleting everything, spinning up expensive resources until the account is shut down, attacking other organisations, or reading the databases with sensitive data.

## Pipelines help, and are themselves a target

Keeping infrastructure in git gives you versions, testing in staging before production, and reusable layered templates. It also lets pipelines scan templates for vulnerabilities on every push. But pipeline runners carry IAM roles too, and a script or payload slipped into a template can run with those permissions: poisoned pipeline execution. Teams pour effort into production, Lat warns, while "the weak link could be any existing pipelines which are used by the development teams."

His last point is easy to forget: IaC deletes as readily as it creates. Know the settings that protect production databases and other critical resources from accidental modification or deletion before someone runs a destroy.

## Who should watch

Engineers new to Terraform or CloudFormation who want the security mental model before they hand a CI runner admin credentials. It is a short, concept-level talk without tool demos; experienced cloud security folks will know the material, but the attack chain is a good one to show a team.

## Related Conf42 talks

- Pawel Piwosz on [security testing Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates) at Conf42 DevSecOps 2021.
- Joshua Arvin Lat on [pragmatic security automation in the cloud](https://www.conf42.com/DevSecOps_2022_Joshua_Arvin_Lat_pragmatic_security_automation_cloud) at Conf42 DevSecOps 2022.
- Madhu Kumar Yeluri on [infrastructure as code with Terraform](https://www.conf42.com/DevSecOps_2024_Madhu_Kumar_Yeluri_infrastructure_code_terraform) at Conf42 DevSecOps 2024.

[Watch the talk on YouTube](https://youtu.be/sswhNIuY6-M).

## Watch the talk

[Infrastructure as Code (IaC) Security Best Practices and Strategies](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
