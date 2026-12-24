# Terraform builds the box, Chef locks it down

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/terraform-provisions-chef-hardens

In short: Karthik Jataprole (Workday) at Conf42 Quantum Computing 2024 on splitting cloud security automation between Terraform provisioning and Chef config

Hand-configured security drifts, and drift is where the breaches live. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Karthik_Jataprole_cloud_security_automation), Karthik Jataprole of Workday makes the case for a clean division of labour: Terraform provisions the cloud resources, Chef configures and hardens what runs on them, and both live in version control so every security change has an audit trail.

It's a short practitioner talk from someone who has used Terraform for about eight years, across AWS, Google Chronicle and Splunk Cloud. It's an overview with one worked example, not a code walkthrough, and the event name aside, there's no quantum in it.

## Why automate security infrastructure at all?

Because people make mistakes in consoles. Manual security configuration is prone to human error and inconsistency, and inconsistency multiplies when your footprint spans Asia Pacific, Europe and the Americas. Jataprole lists the payoffs: consistent configuration in every environment, fewer misconfigurations, better compliance with security best practices, faster deployment and scaling of security infrastructure, and more productive IT teams.

He also points out who benefits beyond the platform team: CERT teams, SOC teams, security compliance and global compliance teams all need to see and trust the same configuration, and a repo gives them one place to look.

## Who does what: Terraform or Chef?

The split is the useful bit:

- **Terraform** provisions: virtual machines, VPNs, VPCs, transit gateways, networks, storage and EBS volumes. You declare an EC2 instance with its volumes and sizes in the code and Terraform makes it so.
- **Chef** configures: installing security software, configuring firewalls, pushing configs, managing LDAP roles and AD groups, using its cookbook repositories.

Together they cover the security infrastructure lifecycle, including automated hardening and patching. On speed, he's a fan: with Terraform "you can scale up, expand, destroy, deploy configurations, everything in a matter of less than two minutes," Karthik Jataprole said at Conf42 Quantum Computing 2024.

## What does it look like in a hybrid estate?

The case study is a large enterprise with a hybrid cloud spanning the US, Europe, Australia, New Zealand and Asia. On-premises servers get their configuration from Chef. Anything in the cloud (AWS, Chronicle, Splunk Cloud) is Terraform, with network security groups and resources described in files like `main.tf` and `networking.tf`, and Chef configuring the security controls on top.

The result: better security posture, less manual effort and faster time to market. His example: once the networking team has the account ready, standing up a service in New Zealand, with VPC network, transit gateways and scaling, takes about an hour, and tearing it down is just as quick.

## What are the gotchas?

- **Learning curve.** Two tools, two languages.
- **Repo hygiene.** Every change checked in, peer reviewed, approved and merged; always work off a fresh pull.
- **Integration.** Existing on-prem security tools need a path into the pipeline.
- **Access to the repo itself.** Keep the Terraform repo restricted to the team that owns it, not open across the company, for compliance reasons. Your infrastructure code is a map of your infrastructure.

Looking ahead, he expects integration with cloud security posture management (CSPM) and cloud workload protection platforms (CWPP), a shift towards policy as code and compliance as code, and more automated security testing and remediation.

## Who should watch

Teams running both cloud and on-prem fleets who are deciding where provisioning stops and configuration management starts. If you already have Terraform and Chef in one pipeline, this will confirm your choices rather than change them.

## Related Conf42 talks

- Joshua Arvin Lat on [IaC security best practices and strategies](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices).
- Pawel Piwosz on [security testing for Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates).
- Hila Fish on [Terraform practices: the good, the bad and the ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices).

[Watch the talk on YouTube](https://youtu.be/RQrUssJRK6Q).

## Watch the talk

[Mastering Cloud Security Automation: A Comprehensive Guide to Terraform and Chef Integration](https://www.conf42.com/Quantum_Computing_2024_Karthik_Jataprole_cloud_security_automation) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
