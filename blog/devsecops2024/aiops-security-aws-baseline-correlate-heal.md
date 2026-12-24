# AIOps for AWS security - baseline, correlate, then let it heal itself

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/aiops-security-aws-baseline-correlate-heal

In short: Indika Wimalasuriya (Virtusa) at Conf42 DevSecOps 2024 on using CloudWatch, DevOps Guru and GuardDuty AIOps to detect, correlate and auto-fix AWS security incidents

Security teams are rarely short of alerts; they are short of alerts worth reading. Indika Wimalasuriya, Associate Director and Senior Systems Engineering Manager at Virtusa, spent his Conf42 DevSecOps 2024 talk on how AIOps on AWS turns that noise into something actionable: baseline normal behaviour, correlate events across services, forecast what is coming, and automate the response with CloudWatch, Lambda and Systems Manager.

It is a broad map of AWS services and seven security use cases rather than a single implementation story, from an AWS Community Builder in cloud operations who clearly lives in this console.

## Why is cloud security operations so hard?

He opens with the Cost of a Data Breach Report 2024: an average breach costs $4.48 million, and 46% of breaches involve customer personal data. Then he walks the lifecycle - identify, protect, detect, respond, recover, govern - and names the cloud-specific pain in each: inconsistent telemetry across multi-cloud, misconfigured cloud-native services, false positives from fragmented detection, playbooks not automated across regions, slow restores of distributed systems, and audit readiness in an estate that scales itself.

The amplifiers are familiar: on-prem to cloud elasticity, monoliths to microservices, and telemetry volume. He calls the last one a data paradox: more data, with less information in it.

## Who owns what?

Before any AI, the shared responsibility model. AWS secures the cloud itself: regions, availability zones, edge locations and the foundation services for compute, storage, database and networking. You secure what you put in it: your content, platforms and applications, IAM, operating systems, network and firewall configuration, client- and server-side encryption, and traffic protection. Then the service tour by lifecycle phase: Security Hub, Organizations, Control Tower, Config and Trusted Advisor to identify; VPC, Shield, WAF, IAM, Cognito and Firewall Manager to protect; GuardDuty, Inspector and Macie to detect; and CloudWatch triggering Step Functions, Lambda or Systems Manager to respond.

His advice on that wall of logos is sensible: AWS offers loads of tools, which doesn't mean you have to use all of them. Pick by need.

## Where does the AI actually help?

The AIOps goal comes in three steps: eliminate incidents with predictive maintenance, detect the rest fast with intelligent alerting, and resolve them with self-healing. CloudWatch supplies metric and log anomaly detection, natural-language query generation and insights for containers, Lambda and EC2. Amazon DevOps Guru, one of his favourite services, baselines the whole account and adds anomaly detection, root cause analysis by correlating data sources, proactive recommendations and cross-service correlation.

The seven use cases are the practical core, each with examples:

- **Anomaly detection in logs and metrics**: API call spikes tied to a possible DDoS, calls from unknown IPs, bursts of failed logins.
- **Event correlation**: failed logins next to outbound traffic, S3 bucket access linked to an unusual IAM role, simultaneous logins from distant regions.
- **Noise reduction**: fewer GuardDuty false positives, duplicate alerts suppressed during maintenance windows, high-risk vulnerabilities first.
- **Forecasting**: DDoS predicted from traffic patterns, IAM role misuse anticipated from past behaviour, patching needs.
- **Automated incident response**: isolate compromised instances, block malicious IPs via firewall updates, revoke compromised credentials.
- **Threat intelligence integration**: block known bad IPs and phishing URLs, enrich logs with threat feeds.
- **Behavioural analytics**: access attempts outside working hours, unusual data transfers by specific users.

On correlation he is blunt about why it matters: "noise is sometimes one of the greatest challenges we face these days," Indika Wimalasuriya said at Conf42 DevSecOps 2024. Detection has improved; finding the real problem underneath it is what costs the time.

## How do you measure whether it worked?

Set goals first (reduce MTTR, shrink blast radius), integrate CloudTrail and GuardDuty data with the AIOps layer, and get security, DevOps and ITIL teams working together. The KPIs he proposes mix security and delivery: MTTD, MTTR, MTBF of customer-impacting incidents, percentage of incidents self-healed, system availability, NPS, and the DORA trio of change frequency, lead time and change failure rate. The closing point: baseline these before you start, or you won't know if you are improving.

## Who should watch

Cloud security and SRE teams on AWS deciding which managed AI features to switch on, and leads who need a structured list of use cases to pitch AIOps internally. If you already run GuardDuty with automated Lambda remediation, the use-case list doubles as a gap check.

## Related Conf42 talks

- Birol Yildiz (ilert) on [AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise), also at Conf42 DevSecOps 2024.
- Indika Wimalasuriya on [AIOps in AWS for predictive maintenance](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance) at Conf42 Incident Management 2024.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops) at Conf42 Chaos Engineering 2022.

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws)

[Watch the talk on YouTube](https://youtu.be/N-0zJKx0KhE).

## Watch the talk

[Securing the Future: How AIOps Drives Operational Resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
