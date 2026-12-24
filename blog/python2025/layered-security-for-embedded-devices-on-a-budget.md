# Layered security for embedded devices that can't afford much

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/layered-security-for-embedded-devices-on-a-budget

In short: Mounika Ponugoti of Qualcomm at Conf42 Python 2025 on secure boot, CFI, ASLR, sanitizers and threat models for embedded devices with tight power and cost budgets.

Embedded devices skip security for the same three reasons every time: cost, power and performance. At Conf42 Python 2025, [Mounika Ponugoti](https://www.conf42.com/Python_2025_Mounika_Ponugoti_device_security_attack), Staff Engineer at Qualcomm, laid out the defences that still fit inside those budgets, from secure boot and control flow integrity to sanitizers and dedicated crypto hardware, and argued for picking them with a threat model rather than a wish list.

Fair warning for the Python track: there is no Python in this one. It is a compact survey of embedded hardening, useful to anyone whose code eventually lands on firmware, and it stays at the checklist level rather than showing implementations.

## Attackers start with what is already known

Ponugoti's picture of the threat is unglamorous. Embedded systems sit in flight controls, healthcare devices, gas pipelines, cars and home automation, and attackers usually begin with the easy doors: default passwords and outdated firmware with buffer or stack overflows that are already public. She cites a study claiming 83 percent of embedded systems lack security features, and notes that breaches cost organisations heavily in damage and recovery. The talk doesn't name the study, so read the figure as context rather than a measurement.

## The baseline: code, boot, network, binary

The first layer is what most teams can do without new hardware:

- **Secure coding practices** to remove buffer overflows and memory corruption at the source.
- **Secure boot**, validating that the firmware being executed is authentic, so nobody injects code during boot or takes over after the OS comes up.
- **Intrusion detection** on the network, alerting an administrator or triggering automated action on suspicious activity.
- **Obfuscation**, randomising symbol names and function calls so reverse engineering a targeted attack takes longer.

## The advanced layer, one mechanism each

Then come the measures that need more care to roll out. Control flow integrity allows only validated execution paths, so an attacker can't jump from one part of the code to another. Address space layout randomisation loads the image at a different place in RAM on every boot, which breaks attacks that depend on fixed addresses. Stack canaries, code encryption and authentication of dynamically loaded modules close other doors. On multi-component systems-on-chip she stresses strict memory access control between components, because one compromised block can otherwise be the path into its neighbours.

Proactive habits round it out: patch regularly, since known issues are what attackers try first, and enable address sanitization and undefined-behaviour sanitization at runtime so crafted inputs can't push the system into undefined behaviour and corrupt memory.

## Budget security with a threat model

The core argument is about trade-offs. You don't have to apply everything. Run a threat model, identify the vulnerabilities that matter for this device, and restrict the risk profile to what fits its constraints. Where performance hurts, she suggests faster implementations of the security algorithms, dedicated hardware accelerators for cryptography, lightweight algorithms to spare the core, and trusted execution environments where the hardware already has them.

Her closing numbers again come from an unnamed study: 80 percent of critical vulnerabilities reduced by regular updates and scanning, and 90 percent of attempted breaches blocked by enhanced protocols. The takeaways are sensible regardless: design security in from day one, layer the defences, keep monitoring, and stay current on emerging threats.

## Who should watch

Firmware and IoT engineers who need a checklist to argue for in a design review, and application developers curious about what "secure by design" means below the operating system. Embedded security specialists will know every item.

## Related Conf42 talks

- [Securing Embedded Systems in IoT: A Practical DevOps Approach](https://www.conf42.com/DevOps_2025_Victor_Oriakhi_iot_embedded_devops) by Victor Oriakhi of SONAE at Conf42 DevOps 2025, the pipeline side of the same problem.
- [Leveraging Blockchain for Secure and Immutable Firmware Updates](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) by Swapnil Shinde of OWASP at Conf42 IoT 2023, on the update path she says attackers love.
- [Building the Edge AI Revolution with Rust](https://www.conf42.com/Rustlang_2025_Anushree_Nagvekar_edge_memory_safety) by Anushree Nagvekar at Conf42 Rustlang 2025, on Rust for AI at the edge, where the same hardware limits apply.

[Watch Mounika Ponugoti's talk](https://www.conf42.com/Python_2025_Mounika_Ponugoti_device_security_attack) or the [YouTube recording](https://youtu.be/maii9nI5eDs).

## Watch the talk

[Enhancing Embedded Device Security: Mitigating Attack Risks Cost-Effectively](https://www.conf42.com/Python_2025_Mounika_Ponugoti_device_security_attack) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
