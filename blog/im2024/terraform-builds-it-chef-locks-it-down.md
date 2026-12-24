# Terraform builds the box, Chef locks it down

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/terraform-builds-it-chef-locks-it-down

In short: Karthik Jataprole (Workday Inc) at Conf42 Incident Management 2024 on pairing Terraform and Chef so security config ships with every deployment

A security group someone clicked together in a console at 2am is a future incident with a timestamp already on it. At Conf42 Incident Management 2024, Karthik Jataprole of Workday Inc makes the case for taking humans out of that loop: provision cloud infrastructure with Terraform, configure and harden it with Chef, and run both from the CI/CD pipeline so every environment gets the same security settings on every deploy.

It is a short, introductory talk: a clean explanation of how the two tools divide the work, not a live demo. If you have written a Terraform module that triggers a Chef run, you already know the shape. If you are still choosing how to combine provisioning and configuration management, it is a quick orientation.

## Why automate security infrastructure at all?

Jataprole starts with the Cloud Security Alliance figure that 93% of organisations have significant concerns about cloud security. His argument is the boring, correct one: manual deployment and management of security infrastructure is slow and error-prone, and the error rate grows with the estate. "As cloud environments grow, automation and tools like Terraform and Chef offer a scalable solution," Jataprole said at Conf42 Incident Management 2024.

Automation also earns its keep with compliance. His deck ties it to HIPAA and PCI DSS: when the policy is code, applying it consistently and proving you did both get easier.

## Who does what: Terraform or Chef?

The division of labour is the heart of the talk:

- **Terraform**, HashiCorp's open source infrastructure-as-code tool, provisions the resources: VMs, networks, storage, databases, security groups. The infrastructure is defined in code, version controlled and repeatable.
- **Chef** configures what Terraform built. Cookbooks and recipes describe the desired state, the Chef Server stores them, the Chef Client runs on each node to make it match, and developers write and test cookbooks on the Chef Workstation. That covers security patches, firewall rules and access policies.

He outlines three ways to wire them together. The plain one: Terraform provisions, then Chef configures. The reusable one: Terraform modules that call Chef cookbooks, so creating a VM and giving it the security baseline become one reusable building block. And Terraform's remote-exec provisioner running Chef commands on newly created instances. On top sits the CI/CD integration, so each deployment provisions and configures with the same standards applied.

## What does it buy you during an incident?

The incident management payoff is speed of remediation. When a vulnerability turns up, you change the cookbook or the module and push the fix across the fleet with Chef, while Terraform handles any infrastructure change such as a modified security group. No ticket queue of servers to patch by hand, no drift between production and staging because someone fixed only one.

The other benefits follow from the same idea: identical configurations across development, testing and production, fewer misconfigurations because nobody is applying policies from memory, and the ability to scale without loosening security to keep up.

## Where does it get hard?

His two case studies are short and come without numbers: a financial institution automating PCI DSS compliance across its cloud environment, which cut the time spent on compliance audits and manual configuration errors, and a healthcare organisation using the pair to keep HIPAA compliance with encryption and access controls deployed automatically.

The challenges slide is the part worth pinning to the wall: growing infrastructure complexity, secrets management (passwords and API keys must not end up in the code you just version controlled), compliance in dynamic environments, and the skills IaC demands. His remedies: modular design, automated compliance checks, and training the team.

## Who should watch

Engineers new to infrastructure as code, and security or compliance teams wondering how provisioning and configuration management fit together. Practitioners who run either tool in anger will want something more advanced.

## Related Conf42 talks

- Pawel Piwosz on [security testing for Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates) at Conf42 DevSecOps 2021.
- Hila Fish on [Terraform practices: the good, the bad and the ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at Conf42 Cloud Native 2022.
- Jeleel Muibi on why [Terraform and Ansible are not an architecture](https://www.conf42.com/Platform_Engineering_2026_Jeleel_Muibi_terraform_ansible_architecture) at Conf42 Platform Engineering 2026.

[Watch Karthik Jataprole's talk](https://www.conf42.com/Incident_Management_2024_Karthik_Jataprole_19_cloud_terraform_chef)

[Watch the talk on YouTube](https://youtu.be/aSYVpqrGnJA).

## Watch the talk

[Automating Cloud Security Infrastructure Deployment: Leveraging Terraform and Chef for Efficient Incident Management](https://www.conf42.com/Incident_Management_2024_Karthik_Jataprole_19_cloud_terraform_chef) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
