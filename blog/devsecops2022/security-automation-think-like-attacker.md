# Two hours a week for security? Then automate, but secure the pipeline too

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/security-automation-think-like-attacker

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 DevSecOps 2022 on the attacks Kubernetes, serverless and ML systems face, and what to automate

In most companies, security gets the hour or two left over after the build work is done. At Conf42 DevSecOps 2022, Joshua Arvin Lat, CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of *Machine Learning with Amazon SageMaker Cookbook*, argues that the only realistic answer is automation - but only after you know which attacks your particular system invites, and only if the automated pipeline itself is locked down.

The talk runs in three parts: why security gets squeezed, what attacks look like against Kubernetes, serverless and ML systems in the cloud, and which automation is worth building.

## Why does security always lose the priority fight?

He starts with an unflattering but familiar ranking. Business owners put short-term financial goals first, long-term goals and customer happiness next, and compliance and security last, on the theory that there's nothing to secure if there's no business. In his example, of a 40-hour week, maybe 35 to 38 hours go to building and one or two to everything else. Nobody prevents attacks in an hour a week.

His opening example is the ML engineer's nightmare. A team pulls a model from the internet and loads it with a library that will happily execute a payload embedded in the file. The payload opens a reverse shell to the attacker's machine, which then behaves like an SSH session into your server. The developer ignored the library's warnings because the deadline came first. Within an hour or so, he says, the whole cloud account can follow, because a reverse shell is only the first link in the attack chain: scanning, exploitation, privilege escalation, lateral movement, exfiltration.

## What attacks should you expect in the cloud?

His core point is that you should design security for your own system rather than copy another company's. The attacks differ by architecture:

- **Kubernetes on AWS.** The public-subnet instance is the obvious risk, but a badly configured cluster is the less obvious one. Teams adopt the shiny tool, put it on their CVs, skip hardening the production configuration, and get attacked a month or two later. Add ineffective logging and monitoring, sensitive data exposure, network misconfiguration, unsecured CI/CD and insecure secret storage.
- **Serverless.** The provider owns the servers, so security lives in your code: code injection, SQL injection (which developers new to serverless may assume is a solved problem), broken authentication from credentials shipped in the frontend, and denial of wallet, where an attacker who can't get code execution settles for making your Lambda run endlessly. His illustrative bill goes from $50 a month to $1 million.
- **Machine learning.** Even a well-secured inference endpoint can leak through crafted inputs: model inversion, model extraction, membership inference and attribute inference attacks against data and model privacy.

On secrets, he's blunt about received wisdom like putting everything in environment variables. "Best practices from an engineering end may not really be best practices, especially if proven wrong by real attacks," Lat said at Conf42 DevSecOps 2022.

## Should you automate everything?

No - only where it makes sense. If something is repetitive and eats time you could spend on more important work, automate it, but do the arithmetic first: five engineers spending a month on automation have a cost in salaries and overheads that the automation has to repay.

Automated pipelines are where it usually pays off. His model pipeline runs dependency and code checks automatically after a push, then a manual approval step where a security engineer runs further checks, then deployment. Without it, teams deploy, run a vulnerability assessment afterwards, roll back, and spend one to two weeks remediating.

## Who secures the pipeline?

The catch is that the pipeline is now a target. He describes poisoned pipeline execution, where an attacker gets their commands run by the pipeline itself, for example through a poisoned configuration file pushed alongside the code. The defence is least privilege for every IAM entity, human or machine, so no cloud resource holds more permissions than it needs and a compromised one can't escalate.

From there the talk moves on to building your own tools where it's cheaper (an automated data integrity checker, automated vulnerability management and report generation), securing infrastructure as code, watching for privilege escalation and continuous security monitoring.

## Who should watch

Developers and DevOps engineers on AWS who own security by default and want a map of what can go wrong across Kubernetes, serverless and ML workloads. It's a broad survey rather than a hands-on tutorial, and the ML attack section is the part you're least likely to have heard before.

## Related Conf42 talks

- Tal Melamed on [serverless security testing](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps) at Conf42 DevSecOps 2021.
- Eugene Neelou on [introducing MLSecOps](https://www.conf42.com/DevSecOps_2022_Eugene_Neelou_ai_introducing_mlsecops_for_software_20), from the same event.
- Joshua Arvin Lat returned with [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

[Watch Joshua Arvin Lat's talk](https://www.conf42.com/DevSecOps_2022_Joshua_Arvin_Lat_pragmatic_security_automation_cloud)

[Watch the talk on YouTube](https://youtu.be/6DsJ01gEkQc).

## Watch the talk

[Pragmatic Security Automation and DevSecOps in the Cloud](https://www.conf42.com/DevSecOps_2022_Joshua_Arvin_Lat_pragmatic_security_automation_cloud) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
