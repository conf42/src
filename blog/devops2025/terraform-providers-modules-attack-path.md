# Your Terraform providers and modules are an unscanned attack path

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/terraform-providers-modules-attack-path

In short: Uri Aronovici, co-founder of ZEST Security, at Conf42 DevOps 2025 shows how a vulnerable provider or malicious module can hand over a cloud account.

Terraform's own documentation warns that it cannot stop a malicious provider or module from exfiltrating sensitive data. At Conf42 DevOps 2025, [Uri Aronovici](https://www.conf42.com/DevOps_2025_Uri_Aronovici_cloud_terraform_hack), co-founder of ZEST Security and a former lead security architect, took that sentence seriously and showed two attack flows, both of which he says he ran into in his career, that turn third-party Terraform code into full control of a cloud environment.

## Providers run with the keys to everything

The setup is quick and clear. Providers are the plugins (written in Go, talking to Terraform core over RPC and to cloud APIs over HTTPS) without which Terraform manages nothing. Modules are directories of `.tf` files you reuse. Both come from three tiers: official (HashiCorp), partner and community, all stored in public GitHub repos. That openness is great for review and equally great for an attacker hunting bugs or slipping in a malicious pull request.

His team analysed ten of the most widely used providers and modules across those tiers and found critical vulnerabilities in every tier, with community components carrying the largest share. Community providers see millions of downloads a month, and in his experience they sit outside the loop: not scanned as part of the SDLC or application security, and IaC scanners catch misconfigurations rather than vulnerabilities in the third-party code itself.

He asks three questions worth answering about your own setup: are you using Terraform in production, do you know which providers and modules you use, and are you scanning them?

## Attack one: an official provider that dropped a label

The first flow uses a 2021 CVE in the official Terraform Vault provider, which he met in production about two years before the talk. The provider failed to configure bound labels for Vault's GCP auth method correctly. The user's code was right; the provider mapped it wrong and left the label empty. An attacker holding a read-only JWT (the kind that leaks into public repos all the time) could authenticate with the admin role, then escalate through the gcloud API to lateral movement, exfiltration or disruption. Official tier, still exploitable.

He adds a quieter point: providers sometimes expose secrets or tokens by mistake, and many of those issues have no CVE at all. You only find them by reading the provider's issue tracker.

## Attack two: a module that brings a backdoor

The second flow is social engineering plus a tiny module. It creates an EC2 instance as advertised, and also passes Base64-encoded user data that installs a backdoor on boot. The trick works because DevOps teams routinely Base64-encode legitimate user data scripts, so nothing looks odd. Run `terraform apply` without reviewing the module, and you've deployed the attacker's access yourself.

## The defensive checklist

His mitigations are practical and mostly free:

- read the docs and the code of every provider and module you adopt, and check other users' feedback
- keep scanning those repos, if only to see how the owners handle vulnerabilities
- pin provider versions and commit the `.terraform.lock.hcl` file
- enable state locking, and audit plans and state files for misconfigurations
- use IaC security scanners early
- restrict CI/CD and log access with IAM, prefer temporary credentials, put VPCs, load balancers and WAFs in the way
- use CWPP tooling to catch malicious traffic, and alert in CloudWatch on any read or write to the state file

## Who should watch

Anyone with Terraform in a production pipeline, and security engineers who treat IaC as configuration rather than code with dependencies. It's short and concrete.

## Related Conf42 talks

- [Harel Safra on the practical guide to creating Terraform providers](https://www.conf42.com/Platform_Engineering_2024_Harel_Safra_terraform_providers_guide) at Conf42 Platform Engineering 2024
- [Peter O'Neill on securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent) at Conf42 SRE 2022
- [Danish Tariq and Hassan Khan Yusufzai on npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023

[Watch Uri Aronovici's talk](https://www.conf42.com/DevOps_2025_Uri_Aronovici_cloud_terraform_hack)

[Watch the talk on YouTube](https://youtu.be/vxcwMg1oanA).

## Watch the talk

[How to hack a cloud production environment with external Terraform manipulation](https://www.conf42.com/DevOps_2025_Uri_Aronovici_cloud_terraform_hack) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
