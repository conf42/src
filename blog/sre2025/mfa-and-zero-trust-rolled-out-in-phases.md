# MFA and zero trust, rolled out in phases starting with critical assets

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/mfa-and-zero-trust-rolled-out-in-phases

In short: Sandeep Jarugula of U.S. Bank at Conf42 SRE 2025 on why identity is the weak point and how to phase in MFA and zero-trust controls.

Most breaches start with someone logging in who should not. That is the premise of Sandeep Jarugula's talk at Conf42 SRE 2025: Jarugula, a Senior Lead Java Full Stack Developer at U.S. Bank, makes the data-driven case for multi-factor authentication plus a zero-trust architecture, and sketches a phased rollout that protects the most valuable systems first.

It is a compact overview, around ten minutes, aimed at teams building the business case rather than configuring an identity provider.

## Identity is the attack surface

Jarugula frames the problem with cost. He cites an average breach cost of $4.45 million globally for 2023, with 83% of breaches tied to compromised identity, and $3.92 million in annual savings for organisations that combine MFA with zero trust. The point for engineers is less the exact figures than the target: if most attacks walk in with stolen credentials, the login flow is your perimeter.

## Three kinds of proof

MFA layers different kinds of evidence: something you know (passwords, PINs), something you have (tokens, cards) and something you are (biometrics). Each factor is another barrier, and he quotes a 99.9% reduction in account compromise when MFA is properly implemented. The operative word is "properly": a second factor that can be skipped or phished back is mostly decoration.

## Verify every request, wherever it comes from

Zero trust drops the idea of a trusted inside. Every access request is verified and authenticated continuously, whether it comes from inside or outside the network. The payoffs he lists are a smaller attack surface, blocked lateral movement and better containment when something does get in. He then walks through sector results he has collected for finance, healthcare and government, including fewer account takeovers in financial services and faster HIPAA compliance in healthcare.

## Roll it out like any risky change

The most transferable part is the integration plan, which reads like a change-management playbook an SRE would recognise:

1. **Assessment**: a full security audit to find vulnerabilities and access risks.
2. **Strategy**: a tailored plan with goals, milestones, resources and stakeholder buy-in.
3. **Pilot**: a controlled trial in selected departments and critical systems.
4. **Phased implementation**: expand gradually, critical assets first, adjusting from feedback.
5. **Continuous optimisation**: keep monitoring and refining as threats change.

## Less friction, not more

The closing section looks at where authentication is heading: passwordless login with biometrics or trusted devices, stronger biometrics with anti-spoofing, behavioural authentication that uses machine learning on user patterns for continuous checks, and adaptive risk assessment that raises or lowers requirements by location, device and activity. His takeaway is that security and user experience have to be designed together, or users will route around the controls.

## Who should watch

Engineers and leads who need to explain MFA and zero trust to stakeholders, or who are planning the order of a rollout. If you already run a zero-trust program, the talk will be familiar ground; for implementation detail, pair it with one of the talks below.

## Related Conf42 talks

- Naveen Kumar Birru on [moving from perimeters to zero trust](https://www.conf42.com/Platform_Engineering_2025_Naveen_Kumar_Birru_perimeters_zero_trust) at Conf42 Platform Engineering 2025.
- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust).
- Samikya Reddy Balguri on [zero trust for cyber defence](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber).

[Watch Sandeep Jarugula's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sandeep_Jarugula_enhancing_cybersecurity_multi)

[Watch the talk on YouTube](https://youtu.be/8Y8foEPovEU).

## Watch the talk

[Enhancing Cybersecurity with Multi-Factor Authentication and Zero-Trust Security Models: A Data-Driven Approach to Modern Defense Strategies](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sandeep_Jarugula_enhancing_cybersecurity_multi) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
