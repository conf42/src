# DevSecOps across AWS, Azure and GCP starts with policy as code

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/devsecops-multi-cloud-policy-as-code

In short: Vamsi Anumolu of iCrossing at Conf42 Chaos Engineering 2025 on shift-left security, policy as code, CI/CD scanning, CSPM and container security for multi-cloud.

Finding a vulnerability a week before release is the most expensive way to find it. At Conf42 Chaos Engineering 2025, Vamsi Anumolu, senior DevOps engineer at iCrossing with 16 years in cloud and platform engineering, argued that teams spread across AWS, Azure and GCP need security built into the pipeline from the first commit, and described the principles and tool categories that get them there.

He calls it an introductory session, and it is: a structured overview for teams starting DevSecOps in a multi-cloud setup, not a tool-by-tool tutorial.

## Shift left, because Friday is too late

Anumolu's opening story will be familiar. In the old SDLC, code moved up through environments and security testing happened just before production. Find a serious issue then and you have about a week before the release to fix it. Shift-left security moves those checks into development, so issues surface while the code is still fresh and cheap to change, and makes security everyone's job rather than the last gate.

The CI/CD half of the idea is to make the pipeline enforce it: security scans, compliance checks and vulnerability assessments run as stages before code deploys to any environment, so every deployment gets the same treatment.

## Three principles for multi-cloud

He reduces DevSecOps for multi-cloud to three principles:

- **Policy as code**: security requirements written as executable code, enforced automatically and identically on AWS, Azure, Google Cloud and the rest, which removes the manual errors of configuring each console by hand.
- **Automated security testing** in the pipeline: SAST, DAST and container security checks that catch vulnerabilities before production.
- **Continuous monitoring and threat detection**, with AI-assisted tools that correlate security events across clouds and spot anomalies for a quick response.

He reports a 40 percent reduction in compliance violations from automated checks and standardised controls, and development cycles at least 25 percent faster when automation and shift-left work together.

## The multi-cloud tax

Running several clouds adds three problems of its own. Vendor lock-in is countered with platform-independent architecture and standardised APIs. Cross-platform discrepancies need one security framework and automated compliance checks so controls don't drift between clouds. Global regulation, GDPR and HIPAA among them, needs data governance that enforces requirements automatically and monitors them in real time.

## Two cases and a toolbox

The talk includes two anonymised case studies. A Fortune 500 retailer with $20 billion in annual revenue automated security scanning and compliance checks across AWS and Azure, with a 35 percent drop in compliance violations, incident response cut from days to hours and three times the deployment frequency. A bank processing over a million transactions a day added vulnerability scanning to CI/CD and found 40 percent more issues during development, with 60 percent fewer production incidents.

The tool categories to look at are cloud security posture management (CSPM) for continuous misconfiguration detection across clouds, cloud SIEM for correlating security data and keeping audit trails, and container security with scanning, runtime protection and policy enforcement for Docker and Kubernetes. His four first steps: audit your current posture across all clouds, write the policies and standards, wire the tools into CI/CD, and set up continuous monitoring with alerts and response procedures.

## Who should watch

Platform and DevOps engineers starting DevSecOps on more than one cloud, and managers who need the vocabulary and an ordered plan. Teams already running policy as code in production will know the material.

## Related Conf42 talks

- [Terraform for Secure Multi-Cloud DevSecOps: Automating Scalable Infrastructure as Code](https://www.conf42.com/DevSecOps_2026_Perumalsamy_Ravindran_terraform_multicloud_iac) by Perumalsamy Ravindran at Conf42 DevSecOps 2026.
- [A Policy-as-Code Approach to RBAC Authorization](https://www.conf42.com/DevSecOps_2024_Graziano_Casto_policy_rbac_authorization) by Graziano Casto at Conf42 DevSecOps 2024.
- [Breaking Down Silos: A DevSecOps Roadmap for Scalable Security Integration](https://www.conf42.com/DevSecOps_2024_Joshua_Arvin_Lat_Raphael_Joseph_Rosario_devsecops_roadmap_integration) by Joshua Arvin Lat and Raphael Joseph Rosario at Conf42 DevSecOps 2024.

[Watch Vamsi Anumolu's talk](https://www.conf42.com/Chaos_Engineering_2025_Vamsi_Anumolu_security_devsecops_operations)

[Watch the talk on YouTube](https://youtu.be/I7-0TI938SI).

## Watch the talk

[Transforming Multi-Cloud Security: DevSecOps Strategies for Resilient and Compliant Operations](https://www.conf42.com/Chaos_Engineering_2025_Vamsi_Anumolu_security_devsecops_operations) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
