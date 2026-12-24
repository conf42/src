# Every third-party service you plug into IoT widens the blast radius

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/prompt2024/iot-third-party-integrations-attack-surface

In short: Pavan Vovveti at Conf42 Prompt Engineering 2024 on a framework for securing IoT integrations with third-party services in smart cities, healthcare and mobility.

Third-party services are why your smart parking app works, and also why a breach at a vendor you have never audited can end up in your database. At Conf42 Prompt Engineering 2024, Pavan Vovveti, a technology professional with over 15 years across the software development life cycle and the last ten focused on security and API work, laid out a framework for integrating IoT systems with third-party services without giving away the keys: authenticate and authorise everything, encrypt every hop, protect data across its whole life cycle, and watch your APIs.

It is a security talk that found its way into a prompt engineering conference, so no LLMs here. It is also a concise checklist, about 15 minutes long.

## Why are third-party integrations the weak spot?

The scale is the first problem. The abstract puts cellular IoT connections at 3.4 billion in 2023, and he cites projections of 75 billion by 2025. Integrations are worth it: they cut costs, avoid reinventing the wheel and bring specialised services such as real-time analysis and predictive maintenance to smart cities, remote patient monitoring and fleet management.

The price is attack surface. "We don't know what software they use, what is the open source softwares or what are the libraries they use," Pavan Vovveti said at Conf42 Prompt Engineering 2024. He describes the scenario every security team dreads: a third-party application integrated with your servers is breached, and the attacker comes through it into your data.

## How should devices and services prove who they are?

- **Authentication**: multi-factor or two-factor for users, and token-based authentication with JSON Web Tokens as a stateless option that scales.
- **Authorisation**: OAuth 2 and OpenID Connect, with role-based, attribute-based or relationship-based access control.
- **Least privilege**, with access rights reviewed regularly.

## How should the traffic be protected?

AES-256 and end-to-end encryption from device to cloud. HTTPS for every API call, MQTT over TLS for lightweight devices, and CoAP over DTLS for resource-constrained ones. VPNs against interception, and digital signatures, certificates and message authentication codes (MACs) against tampering.

## What about the data after it arrives?

He walks the data life cycle from capture and storage through analysis, use and publishing to archiving and purging. Secure boot and authenticated APIs at collection, encryption in transit, encrypted databases with strict access controls at rest, and at the end, secure deletion such as crypto-shredding so the data cannot be recovered.

## Rate limits as an early warning system

The most operational advice is about API gateways. Configure rate limits per backend API, monitor activity against them, and alert well before the ceiling, so that a tier-one operations engineer can investigate the root cause of a sudden traffic peak while it is still a curiosity rather than an outage.

## A smart city that measured the results

His case study is a smart city project in Spain with 20,000 IoT devices: environmental sensors for air quality and noise, smart parking sensors, and adaptive traffic control. The reported results were a 20 percent reduction in pollution levels and a 25 percent decrease in parking-related congestion. The hard parts were scalability, solved with a hierarchical network architecture; interoperability, with support for multiple protocols and standards; and privacy, with end-to-end encryption and data anonymisation.

He closes on what comes next (5G, edge intelligence and quantum-safe encryption) and the balance the talk is named for: functionality against security.

## Who should watch

Engineers and architects connecting devices to vendor platforms in regulated sectors, and anyone who needs a one-page mental checklist for IoT integration security. Experienced security folks will find it a refresher.

## Related Conf42 talks

- Gokul Balaguruswamy Naidu of Amazon on [scalable, secure IoT data management](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security).
- Nathalie Takpah on [IoT and supply chain cyber security](https://www.conf42.com/DevOps_2025_Nathalie_Takpah_iot_supply_chain_security).
- Jonathan Williams on [IoT security threats](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.

[Watch Pavan Vovveti's talk](https://www.conf42.com/Prompt_Engineering_2024_Pavan_Vovveti_securing_iot_integrations)

[Watch the talk on YouTube](https://youtu.be/guLpm9FNNHU).

## Watch the talk

[A Framework for Securing IoT Integrations with Third-Party Services Across Critical Sectors](https://www.conf42.com/Prompt_Engineering_2024_Pavan_Vovveti_securing_iot_integrations) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
