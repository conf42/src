# If you can't manufacture an IoT device securely, it isn't secure

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/iot-security-starts-at-the-factory

In short: Jonathan Williams (Twilio IoT) at Conf42 DevSecOps 2021 on threat models, secure boot and secure factory provisioning as day-one IoT design

IoT security fails long before a hacker shows up: it fails when the MVP ships without it. At Conf42 DevSecOps 2021, Jonathan Williams, Product Manager in Twilio's IoT and wireless business unit, makes the case that device security has to be a system component from the first design review, and that a device you can't provision securely in the factory can't be trusted in the field.

## How big is the problem?

He opens with the numbers. According to the figures he cites, 1.51 billion IoT devices were breached in the first six months of 2021, up from 639 million in the same period of 2020, while the count of connected devices is predicted to reach 50 billion by 2030. Meanwhile device builders treat security as the hoops you jump through after the features work, and retrofitting it into an existing product is hard and expensive.

## What do real incidents teach device builders?

Three cases, none strictly IoT, all with lessons that transfer. Zoom's early client vulnerabilities across Mac and Windows, which the company turned around by taking security seriously fast, with plenty of sleepless nights along the way. Hikvision's connected cameras, compromised through a weak password implementation and a cookie backdoor that the US Department of Homeland Security rated as remotely exploitable with a low level of skill; attackers really did access users' footage. And the Colonial Pipeline ransomware attack: nearly 100GB of data stolen, the pipeline shut for six days, and a ransom of 75 bitcoin, then $4.4 million. He squints and calls the pipeline's computerised equipment an IoT-style device, which is fair enough.

His framing is deliberately not finger-pointing: this happens to someone every day, and it could be you.

## Start with the threat model

Before choosing chips or protocols, decide what you are protecting and from whom. The scale runs from accidental misuse and sloppy defaults (the default password), through rogue employees and untrusted manufacturing partners (the territory ISO 27001 covers), to state-sponsored attackers decapping silicon and injecting power glitches to read flash. The defences differ by orders of magnitude, so the answer shapes everything after it.

Some basics now come from regulation. Legislation in California, Australia and, more recently, the United Kingdom targets weak and default passwords, and standards such as Arm PSA and ISO 27001 cover specific technical and people risks. His take: if you can't jump through those hoops, you probably aren't ready to ship.

## Seven properties, plus two more

For the device itself he leans on Microsoft's white paper on the seven properties of highly secure devices: a hardware-based root of trust, a small trusted computing base, defence in depth, compartmentalisation, certificate-based authentication, renewable security and failure reporting. Microsoft uses custom silicon to get there; Williams notes they can be achieved in other ways.

He adds two that he considers non-negotiable: secure boot and secure factory provisioning. Building secure products at scale means a production process that produces trusted devices even in an untrusted factory, which also protects customer IP and keeps grey-market units from existing. If you can't be sure the device runs your code, you can't trust anything else about it. Jonathan Williams said at Conf42 DevSecOps 2021: "I like to think if you can't manufacture it securely then it certainly isn't secure."

His cautionary example is the many industrial deployments built on the Raspberry Pi, which supports neither secure boot nor a secure factory provisioning step. Great for getting a use case running; secure by design, not really.

## Why teams stay on insecure platforms

The sunk cost of the hardware or software approach already chosen, plus pressure to ship, keeps teams on the insecure path into production. He suggests asking blunt questions at any stage: what happens if our devices are hacked, and is the risk of not switching really worth it? The earlier, the cheaper.

## Who should watch

Embedded engineers, hardware product managers and CTOs of connected-device startups who need a compact checklist and a few memorable incidents for the next roadmap argument. It is a short, high-level talk. The last minute points at Twilio's Microvisor and Super SIM, so expect a brief product mention.

## Related Conf42 talks

- Antoinette Hodes on [IoT devices and saving the toasters](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters) at Conf42 DevOps 2024.
- Gokul Balaguruswamy Naidu on [IoT data security](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security) at Conf42 DevOps 2025.

[Watch Jonathan Williams's talk](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats)

[Watch the talk on YouTube](https://youtu.be/PqE11hbWs6Q).

## Watch the talk

[Overcoming IoT Security Threats from the Start](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
