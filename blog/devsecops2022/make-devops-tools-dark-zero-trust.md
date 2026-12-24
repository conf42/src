# Your CI/CD server is a gold mine, so stop leaving it on the network

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/make-devops-tools-dark-zero-trust

In short: Mike Guthrie (NetFoundry) at Conf42 DevSecOps 2022 on making CI/CD, monitoring and data tools dark with zero-trust networking and OpenZiti

The security audit covers the production app; the CI/CD server that can deploy code anywhere usually isn't in scope. At Conf42 DevSecOps 2022, Mike Guthrie, Senior DevOps Engineer at NetFoundry, argues that DevOps tooling is the softest and richest target in most infrastructure, and shows how his team took theirs dark - no ingress at all - using the open source zero-trust networking platform OpenZiti.

Full disclosure, which he gives himself: NetFoundry develops OpenZiti, and his team was asked to dogfood it. He describes himself as a skeptical DevOps engineer, not a salesperson, and the most interesting part of the talk is what the migration was actually like.

## Why are DevOps tools the target?

"Pretty much every single tool that we use is an absolute gold mine for an attacker," Guthrie said at Conf42 DevSecOps 2022. His list is uncomfortable reading:

- **CI/CD** is an automated code injection system that builds and executes code in every critical place.
- **Monitoring** is a data mining platform with an inventory of everything important, often with remote execution.
- **ETL** is a pile of loosely hacked-together scripts with access to every business-critical data source, feeding a **data warehouse** that lumps it all in one place.
- **Config management** is root access to everything, which makes it the ideal place to plant a crypto miner or a rootkit.
- **Developer access** tends to be all or nothing, because nobody wants friction when production is down.

His gut check: would you turn a pen tester loose on your monitoring or CI/CD system? Most people pass audits by narrowing the scope to the public-facing app. He points out that real breaches have come in through monitoring updates and CI/CD systems precisely because they reach everywhere.

## What does making it dark mean?

His definition of zero trust is the useful kind: assume the network is already compromised, including everything inside the castle walls. Peered VPCs don't count, since compromising one side compromises the other. VPNs that expose a whole private network don't count either.

In OpenZiti there are no IPs and ports to manage, only services and identities. Every laptop, phone, server or application is an identity; everything dials out to a fabric mesh, and nothing can talk until a service policy (an AppWAN, in NetFoundry's terms) says so. Policies work on tags: identities tagged `#datawarehouse` can reach services tagged `#datawarehouse`, much like Active Directory groups but at the network layer. Firewalls and security groups are set to no ingress.

## Good, better, best

He lays out three levels of darkness:

- **Good: network access.** A tunneller or edge router in each data center, no ingress, no peering. Identities reach only the specific services they're granted, which he calls a VPN on steroids that is easier to manage. It solves the classic headache of granting acquired companies or contractors access to one thing without exposing the whole data center.
- **Better: host access.** The tunneller runs on the host itself (a systemd service on Linux, an agent on Windows, a sidecar for containers) and services terminate on localhost, so traffic is never unencrypted off the box. Works for SSH, web access and the rest.
- **Best: application embedded.** Using the Ziti SDK, each application is itself an identity, giving end-to-end encryption from one app to another with no open ports anywhere. This is what NetFoundry considers true zero trust.

## What happened when they switched?

NetFoundry moved its data warehouse and ETL runners, CI/CD system, SSH (dark bastions, a bastion with no open ports), company chat (they replaced Slack with Mattermost, reachable only over Ziti), Grafana, and developer support access via sidecars.

He expected breakage. Instead, because identities and policies could be set up and verified before going dark, they watched traffic shift onto the overlay and knew users had migrated before closing the doors. Switchover day for the data warehouse was a non-event. By the third migration, his slides say, they were moving users without telling them. New tools now start dark from day one; Grafana was spun up that way with minimal effort. With fake DNS names for intercepts, outsiders can't even resolve the services. The bonus: no more red tape for punching holes in firewalls, and audits are easy when the firewall rule is no ingress, full stop.

## Who should watch

DevOps and platform engineers who own CI/CD, monitoring and bastions and suspect they're over-exposed. It's a product-led talk about OpenZiti, but the threat model for DevOps tooling and the good/better/best ladder apply whatever overlay you choose.

## Related Conf42 talks

- Evan Gertis on [a DevSecOps pipeline with zero trust](https://www.conf42.com/DevSecOps_2022_Evan_Gertis_implement_devsecops_pipeline_zerotrust), from the same event.
- Kenneth DuMez on [retiring manual Kubernetes user access onboarding](https://www.conf42.com/DevSecOps_2022_Kenneth_DuMez_goodbye_manual_kubernetes_user_access_onboarding).
- Josh Stella on [minimizing the blast radius of a cloud breach](https://www.conf42.com/DevSecOps_2021_Josh_Stella_Minimizing_the_Blast_Radius_of_a_Cloud_Breach) at Conf42 DevSecOps 2021.

[Watch Mike Guthrie's talk](https://www.conf42.com/DevSecOps_2022_Mike_Guthrie_devops_tooling_dark_side)

[Watch the talk on YouTube](https://youtu.be/T8UjctrFPAk).

## Watch the talk

[Taking Your DevOps Tooling To The Dark Side](https://www.conf42.com/DevSecOps_2022_Mike_Guthrie_devops_tooling_dark_side) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
