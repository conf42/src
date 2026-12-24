# Every sensor in your supply chain is also a way in

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/iot-sensors-widen-supply-chain-attack-surface

In short: Nathalie Takpah of ParcelP at Conf42 DevOps 2025: IoT made supply chains visible and efficient, and widened the attack surface. How to balance the two.

The RFID tag that tells you where a pallet is can also tell an attacker where your network is. At Conf42 DevOps 2025, Nathalie Takpah, Supply Chain Analyst at ParcelP, gave a short talk on how the Internet of Things transformed supply chain operations and what it costs in security: a much larger attack surface, devices without common standards, and sensitive data moving through every stage from raw material to doorstep.

It's a brief, accessible talk from the operations side rather than the security engineering side, which is exactly why it's useful to engineers: it shows how the business sees these devices.

## Why supply chains filled up with devices

Nathalie defines the supply chain broadly: acquiring raw materials, storage, distribution and transport until the product reaches the end user. IoT changed each stage. Shipping companies track consignments with RFID, GPS and barcoded pallets. Warehouse shelves with sensors record the type, colour and quantity of each item removed, which drives restocking decisions; she cites Amazon's shelf-stocking robots. Pharmaceutical companies log storage temperatures. Automotive plants put sensors on machines to call for maintenance before they fail.

To show what companies say they gained, she quotes a Morgan Stanley AlphaWise survey with Automation World, where improved operational efficiency tops the list, followed by productivity, new business opportunities and reduced downtime. The business case for more devices is settled. The security case is the open question.

## The dark side, with real incidents

She groups the weaknesses into three: a lack of standardisation across IoT devices, an attack surface that grows with billions of connected things, and exposure of sensitive data. Her examples are the ones every supply chain security person keeps on a slide: the SolarWinds breach in 2020, where a backdoor in software updates reached thousands of customers including government agencies and Fortune 500 companies; leaked data on over 3,000 Airbus suppliers; and the Mirai botnet's 2016 attack built from compromised cameras and routers. That last one is worth remembering because none of those devices were the target. They were the weapon.

## Security budget should track innovation budget

Her central argument is balance: every investment in connected innovation should come with a matching thought about protecting it, built into every layer instead of bolted on later. The strategies she lists:

- **Zero trust architecture**, assuming any device or network may already be compromised and enforcing strict access control.
- **Endpoint security**: encryption on IoT devices and regular updates.
- **Vendor collaboration** on secure design, so the platforms you buy are built for this.
- **Visibility**, using AI to spot anomalies and blockchain to secure records.
- **Shared standards and threat intelligence** across industry players, so everyone learns about the latest attack at the same time.

The last one is the most underrated. A supply chain is many companies, and an attacker only needs the weakest one.

## Where it goes next

Nathalie closes with a look ahead: autonomous vehicles and self-healing logistics networks, predictive risk management combining AI and IoT, and collaborative cybersecurity frameworks. Her call to action is to prioritise security alongside innovation and to work with government agencies, industry players and tech leaders rather than alone.

## Who should watch

Engineers who build or secure systems for logistics, retail or manufacturing and want to understand how operations teams think about connected devices, and anyone who needs a quick primer to share with non-security colleagues. Security specialists looking for attack techniques or tooling won't find them here; it's a strategy-level overview.

## Related Conf42 talks

- [Gresshma Atluri on defending IoT supply chain ecosystems](https://www.conf42.com/Internet_of_Things_IoT_2025_Gresshma_Atluri_security_supplychain_defense), the engineering follow-up.
- [Brian Contos on interrogating two million enterprise IoT devices](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot).
- [Jonathan Williams on overcoming IoT security threats from the start](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats).

[Watch Nathalie Takpah's talk](https://www.conf42.com/DevOps_2025_Nathalie_Takpah_iot_supply_chain_security)

[Watch the talk on YouTube](https://youtu.be/wKWFDJtOzpk).

## Watch the talk

[The Impact of Internet of Things on Supply Chain Cyber security](https://www.conf42.com/DevOps_2025_Nathalie_Takpah_iot_supply_chain_security) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
