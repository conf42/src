# The startup security team is you, so let the pipeline do the nagging

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/solo-devops-startup-cloud-security

In short: Ryder Damen (Indeni Cloudrail) at Conf42 DevSecOps 2021 on securing a startup cloud alone with pipeline scanners, CSPM, IaC and SOC 2 tools

One DevOps engineer can't make a startup's cloud fully secure, and Ryder Damen says so on his second slide. At Conf42 DevSecOps 2021, the DevOps engineer turned developer advocate at Indeni Cloudrail lays out what one person realistically can do: put scanners in the deployment pipeline, scan the live cloud, move infrastructure into code, buy tooling for the SOC 2 chores, and push application security back to the developers who write the code.

## Who is this talk for?

His past self: a DevOps engineer at a scaling startup without a security background, who knows to keep ports closed and limit blast radius but is no AppSec expert. His career ran from biomedical engineering through web development to DevOps at several startups. The list of things he has been asked to do in that job runs to dozens of items, from migrating everything to AWS and then to GCP, to resetting the breakers after the machine learning engineers all trained at once. His favourite: catching an Uber with the company server in the trunk.

He splits startup security into three buckets: application, infrastructure, and other.

## Application security: turn the scanners on, but don't fail the build yet

Application security covers your source code (the OWASP Top Ten, unsanitised inputs, SQL injection, XSS), your application composition (that Python package last updated in 2008), and penetration testing. He recommends an annual pen test even though it can cost anywhere from about $7,000 to $50,000. Day to day, you won't have time to test the app yourself, so wire tools into the pipeline: GitHub's dependency alerts and Snyk for vulnerable packages, OWASP ZAP for web application testing.

The important part is rollout. You probably weren't the first hire, so expect hundreds or thousands of findings on day one. Ryder Damen said at Conf42 DevSecOps 2021: "Don't allow any of these tools to fail your pipeline."

Instead, surface the findings, set a deadline, and on that deadline fail the pipeline no matter what. To get there, borrow the most senior engineer for half a day to triage, then double your own estimate, because upgrades have a way of breaking four other packages. Ryder Damen said at Conf42 DevSecOps 2021: "you will fix one vulnerability and five new more will come up."

If management won't release engineers for a week, ask for a day at a time and pair with whoever owns the code.

## Infrastructure security: scan what's live, and what's about to be

If you are on one of the big three clouds, it is very easy to build an insecure environment by accident. Two layers of tooling help. Cloud security posture management (CSPM) tools such as Orca Security, Cloudrail and Aqua scan the running cloud against a policy you define and report drift, like a machine in the wrong subnet. But those issues are already in production.

That is the real argument for infrastructure as code. Repeatable infrastructure in version control is nice; being able to scan it before it ships is better. He names tfsec, Cloudrail and Checkov by Bridgecrew. He admits he resisted Terraform for a long time because it looked overwhelming, and that it was easier than he feared.

## The other bucket: everything SOC 2 asks about

Anything that's neither app nor infrastructure tends to land on DevOps at a startup with no IT team: endpoint monitoring for encrypted drives and firewalls, who holds the office keys, office Wi-Fi, the production server on a desktop under someone's desk. He likes Kolide, which lives in Slack and pings a new hire every day until their laptop is compliant (normally his job), and Vanta and Secureframe for SOC 2 compliance, which scan cloud accounts for gaps like missing VPC flow logs and let auditors self-serve.

## Practices that make it survivable

Keep production infrastructure as simple as possible and try the shiny things in a sandbox, even if they'd look good on a CV. Prefer managed services: AWS ECS on Fargate instead of EC2-backed ECS, a bit more expensive but someone else patches it. Ryder Damen said at Conf42 DevSecOps 2021: "You ship the blame and the responsibility to AWS, and for me, that's worth a couple extra hundred dollars a month."

Get teammates to review your Terraform even if they don't know it well. Shift left in a literal sense: shift responsibility for application security onto the engineers writing the code, and make it your job that the pipeline fails when they forget. And keep showing management that more people in this role would be worth it.

## Who should watch

The lone DevOps or platform engineer at a scaling startup who just inherited security and a SOC 2 deadline. Security specialists will find it basic; that's the point. He works for Cloudrail and mentions it among the tools, but the advice holds without it.

## Related Conf42 talks

- Joshua Arvin Lat on [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.
- Eran Bibi on [writing thousands of lines of IaC](https://www.conf42.com/DevSecOps_2021_Eran_Bibi_Writing_Thousands_of_Lines_of_IaC) at the same event.
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).

[Watch Ryder Damen's talk](https://www.conf42.com/DevSecOps_2021_Ryder_Damen_keep_your_startups_cloud_secure_solo)

[Watch the talk on YouTube](https://youtu.be/FyoW5nct3mQ).

## Watch the talk

[How to keep your startup’s cloud secure when your security team is just you](https://www.conf42.com/DevSecOps_2021_Ryder_Damen_keep_your_startups_cloud_secure_solo) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
