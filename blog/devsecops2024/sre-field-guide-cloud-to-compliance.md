# An SRE field guide, from Terraform to HIPAA, in one sitting

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/sre-field-guide-cloud-to-compliance

In short: Nagarjuna Malladi (Oracle) at Conf42 DevSecOps 2024 on the building blocks of SRE - cloud, networking, databases, observability, automation and industry rules

Site reliability engineering is not one skill but about seven, and most job descriptions quietly expect all of them. Nagarjuna Malladi, Principal Software Engineer SRE at Oracle, used his Conf42 DevSecOps 2024 talk to lay those skills out in order: cloud-native infrastructure, networking, databases, observability, automation, the advanced practices like chaos engineering and error budgets, and what changes when the system belongs to a bank, a retailer or a hospital.

Set expectations by the talk, not the abstract. The abstract leans on AI-driven security and chaos engineering; the talk is a survey of the SRE discipline with security woven in as one concern per layer. It is a good map for someone moving into SRE, less so for someone already on call.

## What is SRE for, in one paragraph?

He starts with the Google origin story and three goals: keep services available and reliable, automate operational tasks so manual errors go away, and manage failures so recovery time, and therefore disruption, shrinks. The framing he stresses is proactive: SRE is as much about preventing failures as reacting to them.

## The stack, layer by layer

**Cloud-native infrastructure.** AWS, Azure, GCP and OCI as the platforms; Terraform, CloudFormation and ARM templates for infrastructure as code; Lambda, Azure Functions and Cloud Functions for serverless; Kubernetes, ECS and AKS for containers; IAM, VPCs, security groups and encryption for cloud-native security.

**Networking.** Redundant, low-latency topologies; latency, throughput and jitter monitoring with machine learning for anomaly detection; firewalls, IDS/IPS, VPNs and zero-trust architectures; DNS and CDNs to cut latency. "Networking is the backbone of any distributed system," Nagarjuna Malladi said at Conf42 DevSecOps 2024.

**Databases.** Replication for high availability, backups and geographic distribution for disaster recovery, query optimisation, indexing and caching with Redis or Memcached, sharding and partitioning for horizontal scale, and encryption, fine-grained access control and data masking for security. He admits this one deserved a talk of its own.

**Observability.** Metrics for utilisation, latency and error rates; centralised logging with the ELK Stack or Splunk (and the clouds' own OpenSearch offerings); tracing with Jaeger, Zipkin and AWS X-Ray; alerting on dynamic thresholds and anomalies. His aside on machine learning is practical: it can tell you at what time of day the system runs hot on CPU or load. Underneath it all, SLIs, SLOs and SLAs.

**Automation.** His favourite topic: CI/CD with Jenkins, GitLab CI and GitHub Actions; Ansible, Puppet and Chef for configuration; Python, Bash and PowerShell for the scripts; self-healing and auto-scaling to cut MTTR.

## Where do chaos engineering and error budgets fit?

As the advanced tier. Chaos engineering with Chaos Monkey or Gremlin, controlled failure to find the limits before production does, which he concedes "might seem counterintuitive." Error budgets let a team spend reliability risk deliberately, trading stability against shipping speed. Capacity planning uses machine learning and trend analysis to forecast resource needs.

## Does the industry change the job?

This is the section with the most colour. In financial services the weight is on security, regulatory compliance such as GDPR and SOX, and high-frequency transactions that cannot stop; he names JPMorgan, Capital One and Citibank. In e-commerce it is scale at peak, Black Friday at Amazon or Walmart, and fraud, because the attackers show up exactly when the load does. In healthcare it is HIPAA, interoperability and life-critical systems, where even doctors don't get to see every part of a patient's record.

The security point running through the whole talk is that reliability work and security work share the same controls: access control, encryption, monitoring and automated response.

## Who should watch

Developers and ops engineers moving into SRE who want the whole territory and a reading list of tools in one place, and managers writing an SRE job description. Experienced SREs will recognise every slide; send it to the new hire instead.

## Related Conf42 talks

- Kalyan Dhokte on [the role of SRE](https://www.conf42.com/DevSecOps_2022_Kalyan_Dhokte_role_of_sre) at Conf42 DevSecOps 2022.
- Ricardo Castro on [alerting, SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.

[Watch Nagarjuna Malladi's talk](https://www.conf42.com/DevSecOps_2024_Nagarjuna_Malladi_reliability_sre_practices)

[Watch the talk on YouTube](https://youtu.be/D11iEyeg7MI).

## Watch the talk

[Enhancing System Reliability with Secure SRE Practices: An Expertise-Driven Approach to DevSecOps](https://www.conf42.com/DevSecOps_2024_Nagarjuna_Malladi_reliability_sre_practices) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
