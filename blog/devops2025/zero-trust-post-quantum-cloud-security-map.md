# Zero trust, post-quantum crypto and compliance as code in one map

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/zero-trust-post-quantum-cloud-security-map

In short: Sandeep Batchu of Microsoft at Conf42 DevOps 2025 surveys cloud security beyond the perimeter, from zero trust and AI detection to post-quantum keys.

The network perimeter was a nice idea while everything lived behind it. At Conf42 DevOps 2025, [Sandeep Batchu](https://www.conf42.com/DevOps_2025_Sandeep_Batchu_cloud_security_threats), Principal Software Engineer at Microsoft (speaking for himself, not his employer, as he notes up front), laid out a broad map of what replaces it: zero trust, AI-assisted detection, quantum-resistant encryption, serverless controls and continuous compliance.

Set expectations accordingly. This is a survey across a lot of ground, delivered as principles rather than demos or configs. It works best as a checklist for spotting which parts of your own cloud estate you haven't thought about lately.

## Zero trust means verifying after login too

Batchu's definition is the standard one: assume every user and device is untrusted by default, inside or outside the network, and verify continuously. What he adds is emphasis on the "continuously" part. Continuous authentication watches user behaviour, device health and location after the login, adapting as conditions change, so a stolen session doesn't get a free pass.

Around that he stacks the usual building blocks: MFA, adaptive access policies that change requirements based on context, biometric and passwordless methods, and micro-segmentation with VLANs, software-defined networks and network access controls so that one breached segment doesn't hand over the rest.

## Plan for quantum now, quietly

The section that will be newest to many DevOps audiences is post-quantum cryptography. He points to NIST-approved algorithms built on problems quantum systems can't solve easily, such as lattice-based cryptography, and recommends a hybrid model that pairs classical RSA or ECC with lattice-based schemes. The appeal is backward compatibility: you start the migration without breaking legacy encryption. Add hardware security modules for key storage, automated key rotation, and cryptographic agility, meaning the ability to swap algorithms quickly when the threat model shifts.

## Serverless moves the perimeter to every function

For serverless, the attack surface is the functions, APIs and triggers themselves. His controls are concrete: granular IAM and least privilege per function, input validation and output encoding, function isolation so one compromise doesn't spread. Treat the API gateway as the front door with strong authentication, rate limiting and a WAF in front. Monitor event triggers for unrecognised sources. And scan third-party dependencies continuously, because a function is only as trustworthy as the libraries it imports.

## Compliance as machine-readable rules

The last theme is continuous compliance. Translate regulations into machine-readable rules, bake them into infrastructure as code templates and cloud configurations, monitor for drift in real time, and let automated remediation revert a bad configuration before an auditor finds it. The reports then become audit-ready on demand instead of a quarterly scramble.

He also covers AI-driven threat detection, behaviour analytics and blockchain-backed immutable logs; the talk cites some big percentage improvements for these, so check the recording for the figures and their context.

## Who should watch

Engineers and architects building a cloud security roadmap who want one session that names every major area. If you need hands-on implementation for any single piece, pair it with something narrower.

## Related Conf42 talks

- [Naveen Kumar Birru on implementing zero trust at enterprise scale](https://www.conf42.com/Platform_Engineering_2025_Naveen_Kumar_Birru_perimeters_zero_trust) at Conf42 Platform Engineering 2025
- [Atif Siddiqui on cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023
- [Tal Melamed on the serverless security top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security) at Conf42 Cloud Native 2022

[Watch Sandeep Batchu's talk](https://www.conf42.com/DevOps_2025_Sandeep_Batchu_cloud_security_threats)

[Watch the talk on YouTube](https://youtu.be/j-ZhF_eJjEI).

## Watch the talk

[Beyond the Perimeter: Next-Generation Cloud Security Strategies in an Era of Evolving Threats](https://www.conf42.com/DevOps_2025_Sandeep_Batchu_cloud_security_threats) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
