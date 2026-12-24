# Merge the network and security teams before the tools

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/converged-networking-security-sase-zero-trust

In short: Senior product manager Sharanya Prasad at Conf42 SRE 2025 on converging networking and security with SDN, SASE and zero trust, and why people and process come first.

When ransomware starts moving sideways through a network, the time lost between the network team noticing and the security team acting is time the attacker keeps. At Conf42 SRE 2025, Sharanya Prasad, a Senior Product Manager, argued for converging networking and security into one practice, built on software-defined networking, SASE and zero trust, and made the case that the convergence is mostly about people and process.

It's a strategy talk from a product manager's seat: frameworks, a case study and a roadmap rather than configs.

## Why bother converging

Sharanya's numbers frame the payoff: organisations with unified networking and security see a 15% reduction in breach costs, per the research she cites, along with faster containment and better incident management. Her ransomware example shows the mechanism. An integrated setup can segment the threat automatically, alert the right teams and block lateral movement, where siloed tools would need a human handoff at each step.

## Three technologies doing the heavy lifting

- **Software-defined networking** makes the network programmable, so it scales and adapts like the rest of your infrastructure. Her image: moving from a static road map to real-time traffic control.
- **SASE** (secure access service edge) puts networking and security together in the cloud, protecting users and apps at the edge without backhauling traffic to a data centre for inspection.
- **Zero trust** trusts nobody by default. Every user, device and request is verified each time, posture is tracked continuously, and policies are reapplied when posture changes.

She also points to strong market growth for security service edge, driven by hybrid work and cloud adoption.

## The pyramid: tools are only the second step

The most useful slide is a maturity pyramid. At the base, siloed operations: separate teams, separate tools, separate goals, and the blind spots and delays that come with them. Next, common tools, so both teams work from the same data. Then aligned processes, harmonised workflows, handoffs and incident response, which removes the finger-pointing. At the top, integrated teams that operate as one.

Her conclusion is that true convergence is about people and processes more than any product, which is a refreshing thing to hear from a vendor's product manager.

## AI as the fast path from alert to action

AI shows up as a four-stage loop. Detection scans traffic and behaviour for anomalies, analysis with machine learning filters noise and cuts false positives, response isolates devices or blocks traffic within seconds or escalates to a human, and adaptation retrains models and playbooks after each incident.

## What gets in the way

Sharanya is direct about the obstacles:

- **Skills.** Only 24% of IT professionals are proficient in both networking and security, by her figures.
- **Legacy systems.** Old infrastructure wasn't built to integrate with modern security frameworks. Her line about retrofitting a jet engine onto a propeller plane lands.
- **Organisational resistance.** Teams with their own priorities and tools need change management and executive sponsorship, not just a migration plan.

For cloud-native environments, identity becomes the control plane, security is distributed to every access point including east-west traffic, and protection is designed into the network architecture with microsegmentation, service meshes and cloud-native firewalls.

## A bank and a roadmap

The case study is a global bank whose real bottleneck was response, not threats. It rolled out a SASE framework with integrated SD-WAN and stood up a joint network operations center for both teams. Detection time dropped from hours to minutes, and redundant tools were retired.

Her roadmap: assess the current state and overlaps, define a unified framework with governance and roles, pilot in a controlled environment, then roll out fully with a continuous improvement loop. Start small, measure, expand.

## Who should watch

SREs and platform leads whose incident timelines include a handoff to a separate security team, and managers planning a SASE or zero-trust programme. Hands-on network engineers will want a deeper technical follow-up.

## Related Conf42 talks

- [Atif Siddiqui on cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust).
- [Thibault Koechlin on crowd power and the internet's zero trust architecture](https://www.conf42.com/Chaos_Engineering_2021_Thibault_Koechlin_crowd_power_internets_zero_trust_architecture).
- [Pranshu Srivastava on the power of Cilium for eBPF](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking), for programmable networking at the kernel level.

[Watch Sharanya Prasad's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sharanya_Prasad_building_resilient_digital) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/ng47D7y57PQ).

## Watch the talk

[Building Resilient Digital Infrastructures: Integrating Networking and Security for Agile, Secure Operations](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sharanya_Prasad_building_resilient_digital) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
