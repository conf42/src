# Federated learning keeps the data home, blockchain keeps the receipts

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/federated-learning-with-a-blockchain-audit-trail

In short: Neetu Gangwani (UBS) at Conf42 Internet of Things (IoT) 2024 on pairing federated learning with blockchain for private, auditable AI across clouds

Federated learning lets several organisations train one model without pooling their data; blockchain gives them a tamper-proof record of who changed the model and how. Neetu Gangwani, Associate Director at UBS, argued at Conf42 Internet of Things (IoT) 2024 that the two together, run on cloud AI platforms, answer the trust problem in distributed AI: everyone keeps their data, and nobody has to take anyone's word for the model updates.

It is a framework talk: what each piece contributes, how they fit, and where the open problems are, rather than a production case with metrics.

## What problem is this solving?

Gangwani lists four pressures on distributed AI. Data sensitivity: personal and organisational data that cannot be shared or centralised. Security threats: adversarial attacks such as model poisoning and Sybil attacks. A trust deficit: when organisations or cloud providers collaborate, nobody can see what the others did, so the outputs are hard to trust. And regulation: GDPR and HIPAA demand privacy and accountability.

## Three parts, one job each

- **Federated learning**, which she credits to Google in 2017, trains local models on each party's own data. Only the model updates go to a central server, which aggregates them into a global model and sends it back for the next round.
- **Blockchain** supplies a decentralised, immutable ledger for those updates.
- **Cloud AI** provides the scalable training and serving infrastructure, from pre-trained models and APIs to managed ML platforms.

## What does the blockchain actually record?

This is the part worth the watch. Each model update is treated as a transaction, so every change to the shared model is traceable to who made it and how. Smart contracts automate validation and consensus on updates before they are accepted. Incentive mechanisms reward high-quality data contributions and discourage gaming the system. Cryptographic identity management restricts participation to authorised parties. And the ledger becomes the audit trail compliance teams ask for.

"these transactions should be immutable so that user don't have the rights to remove it, updated or do any modification," Neetu Gangwani said at Conf42 Internet of Things (IoT) 2024.

For privacy beyond keeping raw data local, she adds differential privacy and homomorphic encryption, so even the shared updates leak less. For throughput, layer 2 blockchain solutions to absorb the transaction volume of frequent updates.

## Where would you use it?

Her application list covers healthcare (hospitals collaborating on drug discovery and personalised treatment without exchanging patient records), finance (fraud detection models trained across institutions without exposing transaction data), smart cities, supply chain forecasting, and edge computing, where IoT devices train a shared model while their data stays on the device.

The healthcare case study ties it together: hospitals train on local data, the blockchain secures and records the model updates, and the expected outcomes are better diagnostics, faster drug discovery and GDPR and HIPAA compliance.

## What is still unsolved?

She is upfront that the framework has costs. Scalability needs efficient algorithms such as sharding. Aggregated updates still need protection through secure computation. Incentives have to reward contribution without introducing bias. Blockchain adds computational overhead to every training round. And governance is open; she suggests DAOs for decentralised model and version control.

## Who should watch

Architects in regulated industries looking at cross-organisation ML, and IoT teams wondering how to train on device data without collecting it. It is conceptual, so come for the component map and the list of open problems; there are no benchmarks or code.

## Related Conf42 talks

- Swapnil Shinde on [blockchain for secure and immutable firmware updates](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) at Conf42 Internet of Things (IoT) 2023.
- Kedar Mohile on [privacy-first healthcare AI platforms on a blockchain-enabled architecture](https://www.conf42.com/Platform_Engineering_2025_Kedar_Mohile_enabled_privacy_blockchain) at Conf42 Platform Engineering 2025.
- Mahesh Vankayala on [identity federation in IoT](https://www.conf42.com/Internet_of_Things_IoT_2024_Mahesh_Vankayala_identity_federation), also at Conf42 Internet of Things (IoT) 2024.

[Watch Neetu Gangwani's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Neetu_Gangwani_security_blockchain)

[Watch the talk on YouTube](https://youtu.be/tvop53CzL3g).

## Watch the talk

[Enhancing IoT Security and Privacy in Cloud Environments: Integrating Blockchain and Federated Learning for Cross-Cloud Trust and Compliance](https://www.conf42.com/Internet_of_Things_IoT_2024_Neetu_Gangwani_security_blockchain) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
