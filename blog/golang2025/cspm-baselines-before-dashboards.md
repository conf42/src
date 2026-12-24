# CSPM starts with an inventory and a baseline, not a dashboard

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/cspm-baselines-before-dashboards

In short: Cloud Advisor Vishnuvardhana Reddy Veeraballi at Conf42 Golang 2025 on rolling out Cloud Security Posture Management via inventory, baselines, alerts and auto-fix.

Most cloud breaches that make the news start with a setting somebody forgot, not a zero-day. At Conf42 Golang 2025, Cloud Advisor [Vishnuvardhana Reddy Veeraballi](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) walked through Cloud Security Posture Management (CSPM) as a rollout plan: know what you run, write down what "secure" means for it, then let machines watch for drift and fix it.

Honest scope first: this is a vendor-neutral introduction to CSPM, and despite the Golang track there is no Go code in it. It is a short, structured talk, useful if your team is about to buy or build posture monitoring across AWS, Azure and GCP and you want the order of operations.

## The three moving parts

Vishnuvardhana splits CSPM into three components. Continuous monitoring pulls configuration metadata from the cloud providers' APIs, either from a SaaS vendor or a system you build yourself. A risk assessment layer scans that metadata against frameworks such as the CIS benchmarks, NIST and FedRAMP. Compliance monitoring then works with policy engines to enforce the organisation's own standards and report on them.

None of that is exotic. The value of the talk is in how he sequences it.

## Scope comes before rules

Step one is an inventory of every cloud asset, with two kinds of prioritisation. Qualitative: a service that backs a public-facing application gets attention first. Quantitative: a service you run hundreds of resources on matters more than one you touched once. That inventory also defines what is in and out of scope, and if you are using a third-party CSPM tool, it tells you which of the services you actually use the vendor does not cover at all. That gap is easy to miss when the sales demo looks complete.

Step two is the security baseline. He is clear that vendor rule packs and industry frameworks are templates, not gospel. Some default rules will not apply to your organisation, and severities need adjusting to your own risk tolerance. Treat the default rule pack the way you treat a default linter config: a starting point you are expected to argue with.

## Wire it into the tools people already watch

Only after the baseline does integration come in: SIEM, IAM tooling, and alert routing into something like Jira tickets, with severities you have customised. He describes two ways to connect to the cloud providers. Scheduled scans every 12 or 24 hours are simple. Event-driven integration reacts when a resource changes, updates the inventory and re-evaluates the rules straight away, which is what you want when someone opens a storage bucket at 4pm on a Friday.

The best-practice list that follows is familiar but worth having in one place: least-privilege IAM with MFA, regular vulnerability scans and pen tests, monitoring for unauthorised changes to the baseline itself, tested incident response playbooks with clear escalation paths, and role-based training with simulated phishing.

## Auto-remediation is the end state

The forward-looking part of the talk points at automated remediation playbooks that put a misconfigured resource back to the baseline without a human, plus AI-assisted threat detection, predictive analytics, and posture checks moved into DevOps pipelines so bad configuration is caught before it ships. He also flags zero trust, edge security and preparing cryptography for quantum threats as directions the field is heading. These are signposts rather than worked examples, so expect a map, not a tutorial.

## Who should watch

Platform and security engineers scoping a CSPM programme, and engineering managers who need a shared vocabulary before a vendor evaluation. If you already run Prowler, Security Hub or a commercial CSPM tool in anger, you will know most of this; the inventory-first and baseline-tuning advice is still a good checklist to compare against.

## Related Conf42 talks

- [Posture Management for All](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management) by Ben Rockwood, a second take on posture management.
- [Compliance As Code with Cloud Custodian](https://www.conf42.com/DevSecOps_2021_Ismael_Hommani_Tanguy_Combe_compliance_as_code_cloud_custodian) by Ismael Hommani and Tanguy Combe, for turning baseline rules into code that can also fix things.
- [Inside your cloud databases: the truth about your data security posture](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture) by Mor Manor, on posture at the data layer.

[Watch Vishnuvardhana Reddy Veeraballi's talk](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm).

[Watch the talk on YouTube](https://youtu.be/_iBZ8JjVriY).

## Watch the talk

[Revolutionizing Cloud Security: Leveraging Cloud Security Posture Management (CSPM) for Proactive Defense and Regulatory Compliance](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
