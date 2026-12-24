# Your fish tank thermometer needs prevention, not a detection alert

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/iot-security-prevent-dont-detect

In short: Antoinette Hodes (Check Point Software Technologies) at Conf42 DevOps 2024 on why IoT devices need preventive, zero tolerance security built into the device

By the time a detective control spots the compromised doorbell, it is already a jump host into your network. At Conf42 DevOps 2024, Antoinette Hodes, Security Evangelist at Check Point Software Technologies, argues that IoT and OT devices need a zero tolerance security architecture: preventive controls hardened into the device itself, so it keeps working as intended against today's attacks and tomorrow's zero-days.

It is a vendor evangelist's talk and a strategic one: a tour of the 2023 threat timeline, the regulations arriving, and the business case, rather than an implementation guide.

## Why prevention over detection?

"IoT devices require prevention, preventative security controls rather than detective security controls," Antoinette Hodes said at Conf42 DevOps 2024. Her reasons are the things compromised IoT devices actually do: act as a stepping stone into the network (HVAC administrators connecting straight in from the internet), get ransomed (OT devices included, in the context of Russia and Ukraine), spread laterally through propagation attacks where an infected device hunts for others, steal data, and kick off the cyber kill chain.

The example that sticks is the casino whose smart fish tank thermometer was used as a jump host to extract sensitive data. Nobody threat-modelled the fish.

She frames zero tolerance as three verbs: protecting with preventive controls, ensuring the device is safe (no misuse, no accident, mitigated physical risk) and preserving its intended behaviour. A Ring doorbell and an infusion pump need different postures, but both hold sensitive information.

She also opens with history: the first cyber attack, in 1834, when François and Joseph Blanc manipulated data on France's telegraph system, the equivalent of an internet stock fraud.

## What did 2023 look like?

Her IoT and OT threat timeline for the year:

- **January**: Ghostsec claims the first ransomware encryption of a remote terminal unit (RTU), the kind used by energy companies.
- **March**: Sandworm's CaddyWiper disrupts the Ukrainian power grid, erasing data and causing a massive blackout.
- **June**: the RSOCKS proxy botnet, 350,000 compromised assets from doorbells and garage doors to industrial IoT and phones, built on known vulnerabilities and weak credentials and sold as high-quality proxies.
- **October**: a Wyze Cam vulnerability allowing a reverse shell and takeover.
- **November**: Cybernews researchers hijack 27,044 printers and make them print a five-step guide to securing a printer, the most polite breach of the year. Also November: an attack on Danish critical infrastructure through vulnerable Zyxel devices, with remote code execution and buffer overflows.

The Colonial Pipeline attack is on the list too, and she is careful about it: it was not an IoT attack but an unpatched VPN that shut down operations. Her warning on credentials is practical: default-password lists for IoT, IIoT and OT devices are public, and combined with Shodan or Google dorks, attackers automate the rest.

## Why is IoT so hard to secure?

Complex interconnection, a massive attack surface, devices spanning smart homes to industrial plants, tiny hardware budgets and no standardisation at all. Then there is the data: at rest on the device (the doorbell recording, ideally encrypted), in transit (the video on its way to the cloud) and in use, which she calls the most vulnerable, open to memory manipulation and remote code execution.

Manufacturers are squeezed from both sides. The factory has source repos, build and release management and device security (secure debug lock, root of trust, secure key storage, secure identity). The market has competition, cost against functionality, scaling and supply chain disruptions.

## Regulation is coming, and it says the same three things

Her slide lists the EU Cyber Security Act, Cyber Resilience Act, Radio Equipment Directive, DORA, NIS2, ETSI EN 303 645, the UK PSTI regime and the US Cyber Trust Mark. Their common key elements: secure access and access control, authentication and authorisation (including brute-force protection), and data protection. Security embedded on the device covers all three.

The numbers behind the urgency, from 2022: 26,448 vulnerabilities in total, 4,135 of them critical, which works out to 72 a day with 11 critical ones every day. Twenty-five years ago, she recalls, a 7 or 8 severity put her team in panic mode.

She closes with the Robert Mueller line: "There are only two companies, those that have been hacked and those that will be hacked". Check Point, she adds, has a third category: those that have been hacked and still don't know.

## Who should watch

Security architects and DevOps teams shipping connected devices or running fleets of them, and anyone who needs the regulatory map for IoT in one place. Engineers wanting firmware hardening recipes will find the why here and need to look elsewhere for the how.

## Related Conf42 talks

- Brian Contos on [cameras, CACs and clocks in enterprise IoT](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot) at Conf42 Incident Management 2022.
- Andrey Slastenov on [IoT and 5G devices in the DDoS threat picture](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape) at Conf42 DevSecOps 2023.
- Jonathan Williams on [IoT security threats](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.

[Watch Antoinette Hodes's talk](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters)

[Watch the talk on YouTube](https://youtu.be/eWOOH_QMcok).

## Watch the talk

[Why IoT Devices Mandate a Zero Tolerance Security Architecture. Saving Our Toasters, and Possibly the World!](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
