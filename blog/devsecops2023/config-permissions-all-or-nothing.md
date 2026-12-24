# Your config permissions are all-or-nothing, and that's the bug

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devsecops2023/config-permissions-all-or-nothing

In short: Peleg Porat (Configu) at Conf42 DevSecOps 2023 on why scattered, all-or-nothing configuration access is a security hole, and configuration-as-code

Most teams lock down their code and their infrastructure, then leave the configuration that glues them together spread over a dozen tools with permissions that are either everything or nothing. At Conf42 DevSecOps 2023, [Peleg Porat](https://www.conf42.com/DevSecOps_2023_Peleg_Porat_configurations_weak_link_chain), Co-Founder and CEO of Configu, argues that application configuration is the weak link in the security chain and walks through five ways it breaks: permissions, unencrypted files, monitoring, automation and the defence layers around them.

## What counts as configuration?

Porat starts from the Twelve-Factor App: config is everything that varies between deploys. Code is the logic, configuration is the behaviour. In practice that means environment variables, secrets and feature flags, kept apart from the code and, in most companies, kept apart from each other too: in repos, folders, secret managers, feature flag services, infrastructure tools and cloud vendors. He compares it to having your shirt in one wardrobe and your trousers in another room.

## Why are permissions the first thing to break?

Two problems compound. Storage is fragmented, so nobody has one view of who can read what. And permissions in most of those systems are binary. "Either you have full access to all of your configuration files or you have none," Porat said at Conf42 DevSecOps 2023. That forces a choice between over-permission (the junior developer who can reach the production database) and under-permission (the senior developer who cannot open the one file needed to fix a critical bug, and the downtime that follows).

His answer combines two models. RBAC works like GitHub repo access: a team gets an environment. ABAC works like sharing a single Google Doc: one person gets one value. Configu layers both, so developers and QA get dev and test, DevOps also gets prod, and one named developer can be granted just LOG_LEVEL in production without seeing the database connection string next to it. "In configuration, not everyone needs access to every piece of data."

## Secrets in Slack defeat the secret manager

The unencrypted-file section is the one most readers will recognise. He cites a Facebook breach where hundreds of millions of user records sat on servers without encryption, and blames convenience more than malice: developers keep config in plain text files and paste it to each other on Slack or email. HashiCorp Vault or AWS Secrets Manager does not help if the value then travels as clear text, because everyone assumes it is safe. The fix he proposes is collaboration through one layer that orchestrates the existing stores, so nobody keeps a local plaintext copy.

## Monitoring and automation, briefly

Configuration changes are usually tracked in several tools that each tell part of the story, and alerts arrive after the damage. He wants the same visibility for config that Datadog, Splunk or Prometheus give for code, in one place. On automation, Ansible, Terraform and Puppet already handle infrastructure; application configuration deserves the same, from the developer's laptop to production, with humans still setting the rules and checks.

## Honest scope

This is a principles talk with a vendor close, and it leans heavily on metaphor (castles, mazes, orchestras, a smoke alarm that goes off after the fire). The abstract promises a demo of the open source implementation; the talk describes Configu's approach and points you to github.com/configu/configu rather than showing it running. The RBAC-plus-ABAC section is the part worth taking back to your team, whatever tool you use.

## Who should watch

Platform and DevOps engineers who own environment variables and secrets across many services and suspect their access model is too coarse. Security leads looking for a short framing of configuration risk for developers will find it useful too.

## Related Conf42 talks

- Ismael Hommani and Joachim Rousseau on [cloud application configuration](https://www.conf42.com/Cloud_Native_2021_Ismael_Hommani_Joachim_Rousseau_cloud_application_configuration) at Conf42 Cloud Native 2021.
- Alex Olivier on [decoupled ABAC authorization](https://www.conf42.com/DevSecOps_2023_Alex_Olivier_modernizing_auth_decoupled_abac) at the same event.
- Jeroen Willemsen on [secrets management](https://www.conf42.com/DevSecOps_2021_Jeroen_Willemsen_secretsmanagement) at Conf42 DevSecOps 2021.

[Watch the talk on YouTube](https://youtu.be/kmPRZ7ahw4k).

## Watch the talk

[Configurations: The Weak Link in the Security Chain](https://www.conf42.com/DevSecOps_2023_Peleg_Porat_configurations_weak_link_chain) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
