# Conf42 IoT 2023: devices that touch the physical world

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/iot-2023-roundup-devices-that-touch-the-world

In short: The Conf42 IoT 2023 roundup - 13 talks on IoT testing and protocols, device security, the carbon cost of connected things, and edge data tooling.

[Conf42 Internet of Things (IoT) 2023](https://www.conf42.com/iot2023) went out on December 14 with 13 talks, and the thread that tied them together was a plain one: IoT is the part of software that touches physical things. Water meters leak, robots move, firmware lands on devices nobody can reach, and every connected sensor draws power. The talks split cleanly into four tracks (deep dives, security, sustainability and tools), with speakers from AWS, Cloudera, StreamNative, StarTree, Signify (Philips Lighting), Energy Vault, OWASP and a handful of smaller engineering shops.

## How do you test and wire a system made of layers?

[Vipin Jain](https://www.conf42.com/Internet_of_Things_IoT_2023_Vipin_Jain_endtoend_testing_strategy) of Metacube Software opened the deep-dive track with an end-to-end testing strategy for IoT. His argument: testing each component is not enough when many applications work in tandem, so deconstruct the system into layers, build small automation around each, and blend unit, integration and end-to-end tests. The more complex the solution, the more the unit tests matter. His summary of the field is fair: IoT testing is challenging, not difficult.

[Samarth Gupta](https://www.conf42.com/Internet_of_Things_IoT_2023_Samarth_Gupta_communication_protocols) of Think Future Technologies took the layer below that, the protocols. Wired first (UART, I2C, SPI between sensors and microcontrollers, Modbus on the factory floor), then the wireless options that seem to multiply every other week. It's a useful map for anyone who knows HTTP well and has never had to pick a bus.

[Mayank Aggarwal](https://www.conf42.com/Internet_of_Things_IoT_2023_Mayank_Aggarwal_accelerate_enterprise_technology) of CG Infinity covered the enterprise angle, showing with live demos how companies can add IoT to their processes while keeping existing systems intact.

## What can a few devices and a model actually do?

Two talks put machine learning on real hardware. [Vishwajeetsingh Desurkar](https://www.conf42.com/Internet_of_Things_IoT_2023_Vishwajeetsingh_Desurkar_dots_magic_ruby) of SimplySmart Technologies, which builds end-to-end water management, showed anomaly detection for maintenance problems and abnormal usage, written in Ruby. Yes, Ruby, and he spends a section answering exactly that objection.

[Youhana Hana](https://www.conf42.com/Internet_of_Things_IoT_2023_Youhana_Hana_build_smart_robot_aws) of AWS went bigger: robot fleets. With an estimate of 20 million robots by 2030, he walked through AWS IoT RoboRunner for mixed fleets, a CI/CD pipeline that tests new behaviour in RoboMaker simulation before the container images reach real robots, and IoT Greengrass for over-the-air updates at the edge.

## Why does IoT security hurt more?

The security track started from the stakes. [Susie Su](https://www.conf42.com/Internet_of_Things_IoT_2023_Susie_Su_ai_revolution_security_workforce) of Signify (Philips Lighting) mapped where AI and IoT meet, walked five real AIoT use cases and made the case that IoT security has to come first, because a compromised device acts on the physical world rather than just leaking a database.

[Swapnil Shinde](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) of OWASP looked at firmware distribution across the 15 billion connected devices he cited from a 2023 report. His design records update hashes on a blockchain (public, or private with Hyperledger or Polkadot Substrate) with the binary on IPFS, so a tampered image fails verification, and he demoed it from a hackathon project. [Raed Ahsan](https://www.conf42.com/Internet_of_Things_IoT_2023_Raed_Ahsan_steganography_hackers) of Rsecurity showed the attacker's side: steganography, hiding payloads and stolen data inside ordinary media files, as a way into individual IoT devices.

## Does a connected device have a carbon bill?

Yes, and two talks put numbers on it. [Dr. Anubha Jain](https://www.conf42.com/Internet_of_Things_IoT_2023_Dr_Anubha_Jain_green_sustainability_smart_living) of IIS University projected IoT devices growing from 9.7 billion to 29.4 billion between 2020 and 2030 and argued for building hardware-, energy- and carbon-efficient applications from the start, through green coding, low-code development and automated quality monitoring.

[Olivier Bierlaire](https://www.conf42.com/Internet_of_Things_IoT_2023_Olivier_Bierlaire_your_cloud_emits_co2) of Carbonifer moved the question to the backend those devices talk to. His talk explains the three emission scopes, the Green Software Foundation's SCI (software carbon intensity) formula, and how to estimate emissions when you run on a public cloud and can't put a probe on the hardware. If you think the cloud is someone else's chimney, this is the 30 minutes that changes your mind.

## The tools that move edge data

The tools track was all about getting data off devices and making sense of it fast. [Tim Spann](https://www.conf42.com/Internet_of_Things_IoT_2023_Tim_Spann_David_Kjerrumgaard_flipn_stack_edge_ai_flink_nifi_pulsar) of Cloudera and David Kjerrumgaard of StreamNative presented the FLiPN stack: Apache NiFi (with MiNiFi agents on devices) to scoop data up, Apache Pulsar to carry it, including a topic per device at scale, and Apache Flink to process and join it. Everything is Apache, which is either a feature or a dependency diagram, depending on your mood.

[Madhumita Mantri and Suvodeep Pyne](https://www.conf42.com/Internet_of_Things_IoT_2023_Madhumita_Mantri_Suvodeep_Pyne_business_metrics_startree_thirdeye) of StarTree tackled what happens after the data lands: troubleshooting real-time business metrics with StarTree ThirdEye, anomaly detection on large time series, and a live demo of drilling from an alert to its cause. [Tadeh Hakopian](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) of Energy Vault closed the track with digital twins for buildings, built from IoT, cloud and data, and a sensible plea to start simple and agree on shared data standards before reaching for the 3D model.

## Thanks to the partners

[unpack.tech](https://www.unpack.tech/) joined as newsletter partner, alongside media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv), [CodeCrafters](https://codecrafters.io/?r=2qF), [SOLID jobs](https://solid.jobs/offers/it) and [IT Schulungen](https://www.it-schulungen.com/).

Every talk is on the [Conf42 IoT 2023 page](https://www.conf42.com/iot2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrDhPVDMmD7TZkyouPgQv5kD). The series returned a year later as [Conf42 IoT 2024](https://www.conf42.com/iot2024).
