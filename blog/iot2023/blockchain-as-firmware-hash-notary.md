# Put the firmware hash on a chain the attacker can't rewrite

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/blockchain-as-firmware-hash-notary

In short: Swapnil Shinde (OWASP) at Conf42 IoT 2023 on securing OTA firmware updates by verifying update hashes against a private blockchain

Over-the-air updates have a single point of failure: the server that holds both the firmware and the hash the device checks it against. Compromise that server and the attacker signs their own homework. At Conf42 IoT 2023, Swapnil Shinde, an OWASP contributor, shows how to move the hash, and optionally the binary, onto a private blockchain, so a device verifies every update against a ledger nobody can quietly edit, then demos it on an ESP32.

It is a practical talk with a live demo, built on a hackathon project and published research. The demo shows the happy path; the attack results come from the papers he cites, which he says plainly.

## Why OTA is the soft spot

Shinde opens with the scale: 15.14 billion connected IoT devices in 2023, with 29.42 billion expected by 2030, and consumer devices making up 67.5% of them. The 2022 reports he cites show a 77% increase in malicious firmware update injection and a 60% surge in DDoS attacks targeting OTA updates.

Wired updates are safe and impractical, since nobody recalls a fleet to a service centre. Wireless updates expose ports and radio links. He lists three attacks: man-in-the-middle, where the device pulls a malicious image from a spoofed server; DDoS, which floods the update server until devices can't get updates (IP allowlisting helps); and the worst one, the compromised central server, from which an attacker can create or modify an update and push it to the whole fleet.

The normal flow makes that last case obvious. The vendor compiles C or embedded C into one binary, uploads it, gets a location back, sends an MQTT message telling devices where to pull it, and the device checks the hash it downloaded alongside the binary. Swapnil Shinde said at Conf42 IoT 2023: "But this is centralized, why not replace it with blockchain?"

## What the chain adds

He gives a quick primer for people who haven't touched blockchains: blocks hold data plus the previous block's hash, nodes add the network and consensus, and a tampered node gets re-synced from its peers. Three properties matter here. An immutable ledger keeps recorded update transactions unalterable. Smart contracts enforce update rules such as time constraints and cryptographic verification. Decentralisation means an attacker has to take on many nodes, not one server.

Public chains are out, because anything you write is public. For a private network he lists three routes: Ethereum's Geth with a custom genesis block, Hyperledger Fabric from the Linux Foundation, or Polkadot's Substrate in Rust. The consensus choice is a cost trade-off: proof of work is secure but resource hungry, and lighter mechanisms give up some security.

## Three functions do the work

The reference design on Hyperledger Fabric deploys a smart contract (chaincode) with three calls exposed as REST APIs:

- **push**: the vendor records update name, version and firmware hash, and gets a transaction ID.
- **verify**: the device sends the transaction ID and the SHA-1 hash it computed from the binary it received, and gets back valid or invalid.
- **query**: returns the verification status.

An invalid hash means the device rejects the update and stays on the old firmware. That requires modifying the device's OTA library so it can call the chain's RPC or HTTPS endpoints. The cited research ran man-in-the-middle and denial-of-service attacks against this design and couldn't get a malicious update installed: a spoofed image fails verification, and a DDoS that blows the update's time constraint just makes the update fail and roll back.

## The ESP32 demo

The hackathon build runs on HyperSDK from Ava Labs. The firmware binary goes to IPFS, so the file itself is immutable too, and the chain stores its IPFS URL with the hash. Devices can't hold a wallet, so a separate service handles signing and exposes HTTP endpoints the device can call, the same role Infura plays for Ethereum. On the device side, the team forked the ElegantOTA library to call the chain before installing.

The live run is satisfyingly small: change a dot to a plus in the firmware, rebuild, create a project and an update through the vendor service, trigger the update on the ESP32, watch it send its computed hash to the chain, get valid back, and start printing plus signs over serial. Attacks aren't demoed, because the project was still in development.

One thing worth doing if you build this for real: use a stronger hash than SHA-1 in the verify call.

## Who should watch

Embedded and IoT engineers responsible for OTA pipelines, and security folks curious whether blockchain earns its place anywhere in IoT. Here it has a narrow, defensible job, a tamper-evident notary for firmware hashes, rather than everything at once.

## Related Conf42 talks

- Gresshma Atluri on [IoT supply chain defence](https://www.conf42.com/Internet_of_Things_IoT_2025_Gresshma_Atluri_security_supplychain_defense) at Conf42 IoT 2025.
- Nathalie Takpah on [IoT supply chain security](https://www.conf42.com/DevOps_2025_Nathalie_Takpah_iot_supply_chain_security) at Conf42 DevOps 2025.
- Neetu Gangwani on [blockchain for IoT security](https://www.conf42.com/Internet_of_Things_IoT_2024_Neetu_Gangwani_security_blockchain) at Conf42 IoT 2024.

[Watch Swapnil Shinde's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware)

[Watch the talk on YouTube](https://youtu.be/6WguTfdHV3A).

## Watch the talk

[Leveraging Blockchain for Secure and Immutable Firmware Updates](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
