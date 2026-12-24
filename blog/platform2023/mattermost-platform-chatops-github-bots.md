# Mattermost's internal platform is a GitHub label and a slash command

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/mattermost-platform-chatops-github-bots

In short: Spiros Economakis (Mattermost) at Conf42 Platform Engineering 2023 on dogfooding the SaaS platform as an IDP via GitHub bots and ChatOps

The best internal developer portal might be the one nobody has to open. At Conf42 Platform Engineering 2023, Spiros Economakis, Head of Cloud Infrastructure at Mattermost, explains how his team built Mattermost Cloud once for paying customers and then reused the same SaaS platform as the internal platform for developers, sales, support and DevRel, driven entirely from GitHub labels and chat slash commands.

The team motto is build once and for all. The talk is a real case study with real bot names, and it doubles as an argument for dogfooding.

## How did Mattermost Cloud come together?

Spiros walks the software development lifecycle. Planning looked at team capacity, structure, cost and milestones, under a Dev and Ops collaboration model. Requirements (the ideal customer profile, SLOs and SLAs, incident response, scale to thousands of workspaces, security and compliance) led them to add an SRE team that takes code into production once production readiness reviews pass. Four teams came out of it, including SRE, automation and tooling, and delivery.

The design runs on AWS with RDS Aurora and Kubernetes. A command-and-control cluster hosts the customer portal, customer web server and the provisioner, the central point of management that tells the Mattermost operator in worker clusters to create a customer's workspace. A fleet controller does housekeeping, hibernating and deleting inactive workspaces.

## Why test on the production-grade platform?

Testing a SaaS platform at scale with full automation would take a lot of effort, cost a lot and slow the launch. So they chose not to over-automate. They automated the critical paths and used the SaaS platform itself as the golden path for dev, support and demo environments. Internal users became early adopters on a platform identical to the customers' one, which surfaced bugs early and kept the same SLO mindset in test environments.

## What does self-serve look like for developers?

The constraint: developer experience happens only in tools people already use daily, which at Mattermost means GitHub and Mattermost itself.

**Spinwick** is a GitHub bot that watches pull request labels. Add the setup cloud test server label and it comments that it is creating a server; about a minute later it posts the access link and shared credentials. Spiros said at Conf42 Platform Engineering 2023: "So if I remove the label, it's going to destroy the server." Merging or closing the PR destroys it too. Forgotten PRs are handled by the same fleet controller that hibernates idle customer trials, and later deletes them.

**Mattermod** automates the rest of the PR workflow with slash commands in comments: checking that open source contributors signed the contributor agreement, updating a branch from its target, cherry-picking a fix onto release branches (his example is release-8.0), running and cancelling end-to-end tests on the SaaS platform, and labelling stale PRs.

## And for people who never open GitHub?

ChatOps. The Cloud Bot plugin creates and manages test environments from any Mattermost channel or a DM to the bot. Type `/cloud create test-con42`, get an installation started, check `/cloud list`, then receive a DM with URL and credentials when it is ready. Flags compose richer setups for sales or support, for example `/cloud create cloudweek --license e20 --test-data --size miniHA --filestore bifrost`. A monitoring control plane lets anyone read their workspace and provisioner logs.

So the internal developer platform turns out to be a set of small services (Spinwick, Mattermod, Cloud Bot and a few more) over the customer platform. Three control planes, customer, developer and non-developer, all hit the same IDP without knowing what runs underneath.

## What did they learn?

Flexibility and reuse gave confidence that daily changes were stable. The experience has to live where people already work, not in one more new tool. Run surveys and listen to internal and external customers. And use your own product, which Spiros calls the only way to know if what you built is meaningful for customers.

## Who should watch

Platform teams designing self-service before they buy a portal, and anyone with a SaaS product wondering whether its own platform could be the internal one.

## Related Conf42 talks

- George Hantzaras and Dan Mckean on [building a self-service DBaaS for your internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform) at Conf42 Cloud Native 2023.
- Caio Medeiros Pinto on [three practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad), including using your own platform, at the same event.
- Romano Roth on [the digital factory](https://www.conf42.com/Platform_Engineering_2023_Romano_Roth_the_digital_factory) at the same event.

[Watch Spiros Economakis's talk](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_)

[Watch the talk on YouTube](https://youtu.be/FsUQor3PbKI).

## Watch the talk

[Building a Platform with self-serve powers using ChatOps and Github Bots](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
