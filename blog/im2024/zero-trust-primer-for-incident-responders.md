# Zero trust means the breach stays in one room

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/zero-trust-primer-for-incident-responders

In short: Samikya Reddy Balguri (Caterpillar) at Conf42 Incident Management 2024 on zero trust - continuous verification, microsegmentation, least privilege

The perimeter model has one job and one failure mode: once someone is inside, they can walk anywhere. At Conf42 Incident Management 2024, Samikya Reddy Balguri, Principal Application Security Engineer at Caterpillar, gave a structured introduction to zero trust architecture: why the perimeter stopped making sense, the principles that replace it (never trust, always verify; microsegmentation; least privilege), the tools that implement it, and what makes rollouts hard.

It is a primer rather than a war story, a good first talk on zero trust for engineers and incident responders who want the vocabulary and the moving parts in one place.

## Why did the perimeter stop working?

Remote workforces, SaaS applications and IoT devices connect and disconnect constantly, so the network is no longer a neatly defined space. Attackers get in through weak VPN configurations, poorly secured APIs or a single compromised IoT device, and in a traditional setup one compromised system can cost you the whole network through lateral movement.

Zero trust flips the basis of trust from network location to identity, device posture and context. "Zero trust is not just about keeping the bad guys out, it's about constantly questioning who and what is allowed in and why," Samikya Reddy Balguri said at Conf42 Incident Management 2024.

## What does never trust, always verify mean in practice?

Every access request is evaluated on multiple factors wherever it comes from, and verification doesn't stop at login. The session is checked continuously against device health, location and behaviour: is the device jailbroken, is it patched and on a current OS, is the request coming from an unusual location, does the user's access pattern match their normal one? She calls this a risk-based access control model.

Microsegmentation breaks the network into small isolated zones with traffic inspected between them, virtual firewalls inside the environment. If a threat gets into one segment, it stays there. Least privilege, which she calls non-negotiable, limits what an attacker can do with any access they do gain. For incident responders, those two together are the difference between containing an intrusion and rebuilding the network.

## What are the building blocks?

Her four components:

- **Identity and access management**: MFA tied to a central identity provider, and SSO with continuous re-evaluation throughout the session.
- **Microsegmentation**: software-defined networking (SDN) or network access control (NAC) to put micro-perimeters around databases, applications and individual workloads instead of one flat network.
- **Behavioural analytics**: machine learning watching how users and devices access resources, not just who, to raise alerts before a breach.
- **Policy enforcement points**: checkpoints at the network, application and user layers where traffic is validated against policy, using next-gen firewalls, IDS/IPS and secure web gateways.

## How do you roll it out?

Start with identity, because passwords alone aren't enough and MFA is the cheapest big win. Then segment, with tools such as VMware NSX or Cisco Application Centric Infrastructure for software-defined policies on which workloads may talk to each other. Her example: finance has no business talking to the HR system unless it is absolutely necessary. Then enforce policy at every layer, using orchestration from vendors such as Palo Alto Networks or Fortinet so policies update automatically as threats emerge.

## What makes it hard?

She is direct about the friction. Users and IT staff push back on continuous authentication because it feels cumbersome, so education matters. Legacy systems were not designed for zero trust and may need upgrades or workarounds like virtual patching and network-level access controls. Continuous verification adds latency if the infrastructure isn't built for the extra checks. And the cost covers technology, training, processes and sometimes a network redesign.

Looking further out, she expects AI to adjust policies dynamically as threats emerge, blockchain-based decentralised identity to remove single points of failure, quantum-resistant encryption to become necessary, and zero trust to stretch to cloud and edge. Her adoption examples are general: US government agencies using it against insider threats, and finance and healthcare companies reporting fewer breaches, with GDPR and HIPAA pushing in the same direction. The talk doesn't put numbers on those results, so take it as the conceptual map rather than a business case.

## Who should watch

Engineers and incident responders new to zero trust, and teams about to start an IAM or segmentation project who want the full picture first. Security architects already running a zero trust programme will know the material.

## Related Conf42 talks

- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Jonathan Vila on [securing microservices with a zero trust approach](https://www.conf42.com/Kube_Native_2023_Jonathan_Vila_secure_microservices_zerotrust_approach) at Conf42 Kube Native 2023.
- Ammar Khan on [zero trust security](https://www.conf42.com/JavaScript_2024_Ammar_Khan_zero_trust_security) at Conf42 JavaScript 2024.

[Watch Samikya Reddy Balguri's talk](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber)

[Watch the talk on YouTube](https://youtu.be/UXiDi6I-RJg).

## Watch the talk

[Revolutionizing Incident Management with Zero Trust Architecture: A Data-Driven Approach to Mitigating Cyber Threats](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
