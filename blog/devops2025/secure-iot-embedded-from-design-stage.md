# Secure IoT devices from the design stage, then keep patching

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/secure-iot-embedded-from-design-stage

In short: Victor Oriakhi, design engineer at SONAE, at Conf42 DevOps 2025 on applying DevOps habits to embedded IoT security, from secure boot to remote patches.

An IoT camera can be compromised with a screwdriver and a circuit board, not just a packet. At Conf42 DevOps 2025, [Victor Oriakhi](https://www.conf42.com/DevOps_2025_Victor_Oriakhi_iot_embedded_devops), design engineer at SONAE, gave a compact introduction to securing embedded IoT systems with a DevOps approach: build security in from the design stage, test it in the pipeline, and keep monitoring and patching after the device ships.

It's an overview for people new to embedded security or new to applying DevOps practice to hardware. Expect principles and examples rather than toolchains.

## Embedded devices are the quiet brains

Oriakhi frames embedded devices as the brain behind modern robotics and IoT, doing specific jobs silently inside larger systems. His examples range widely: healthcare monitoring that tracks a patient's health, supply chain systems following goods between production stages, home thermostats, and critical infrastructure like railway systems and smart grids. The breadth is the point. The same class of small, connected, long-lived computer sits in all of them, and every one is a target.

## Three layers of risk

He sorts the threats into three levels, which is a handy mental model:

- **Hardware**: physical tampering, such as plugging a circuit into an IoT camera to pull sensitive data from it.
- **Firmware and software**: outdated firmware, unpatched software and weak encryption, all of which attackers will find if nobody updates them.
- **Communication protocols**: devices lean heavily on Wi-Fi and Bluetooth, and unsecured links can be intercepted.

The hardware layer is the one web-focused DevOps teams tend to forget. Your pipeline can't fix a debug port left open on the board.

## What DevOps adds to embedded work

His argument for DevOps here is about speed and repetition. Continuous monitoring catches vulnerabilities in real time. Automated security testing in the CI/CD pipeline can simulate attacks on IoT devices to find weaknesses before deployment. And because detection and response are automated, issues get resolved faster.

## Design-time controls, post-deployment habits

The practical core is two lists. At design time: encrypt communications with TLS, use secure boot so the device only starts trusted software, and use trusted platform modules to protect hardware integrity, validating security at every stage from design through deployment to maintenance.

After deployment: log and alert on unusual activity so a breach raises an automated alert, and run patch management with regular firmware and software updates delivered remotely, so fixing a fleet doesn't need someone physically visiting each device.

He ties it back to business value too. Devices that aren't easily exploited earn user trust, get adopted, and open new markets, which is a useful line to have ready when someone asks why the security work is on the roadmap.

## Best practices and takeaways

His closing checklist: embed security at each stage of the lifecycle, run threat modeling and risk assessments regularly, use secure protocols like HTTPS and TLS, integrate security testing into CI/CD, monitor and patch after deployment, and write clear, actionable protocols for responding to incidents before you need them.

## Who should watch

Designers, systems engineers and DevOps engineers starting on connected hardware, or software teams inheriting a device fleet. Embedded security veterans will find it familiar ground.

## Related Conf42 talks

- [Jonathan Williams of Twilio IoT on overcoming IoT security threats from the start](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021
- [Swapnil Shinde on blockchain for secure, immutable firmware updates](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) at Conf42 IoT 2023
- [Gresshma Atluri on defending connected device ecosystems in the supply chain](https://www.conf42.com/Internet_of_Things_IoT_2025_Gresshma_Atluri_security_supplychain_defense) at Conf42 IoT 2025

[Watch Victor Oriakhi's talk](https://www.conf42.com/DevOps_2025_Victor_Oriakhi_iot_embedded_devops)

[Watch the talk on YouTube](https://youtu.be/nrLOdajjKB0).

## Watch the talk

[Securing Embedded Systems in IoT: A Practical DevOps Approach](https://www.conf42.com/DevOps_2025_Victor_Oriakhi_iot_embedded_devops) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
