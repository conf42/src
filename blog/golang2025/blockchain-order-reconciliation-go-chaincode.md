# Reconciling supply chain orders on Hyperledger Fabric with Go chaincode

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/blockchain-order-reconciliation-go-chaincode

In short: Venkata Anil Kumar Nilisetty of Cognizant at Conf42 Golang 2025 on Hyperledger Fabric, Go smart contracts and Kafka for multi-company order reconciliation.

When a buyer, a supplier and a logistics firm each keep their own copy of an order, someone ends up reconciling three spreadsheets by email. At Conf42 Golang 2025, [Venkata Anil Kumar Nilisetty](https://www.conf42.com/Golang_2025_Venkata_Anil_Kumar_Nilisetty_blockchain_supply_order), Java Full Stack Lead Developer at Cognizant, presented a design that replaces that loop with a shared Hyperledger Fabric ledger, smart contracts written in Go, and a cloud-native microservice stack around it.

This is one of the few blockchain talks where the chain is the boring, permissioned kind, which is exactly what multi-company back-office work needs.

## The cost of disagreeing about an order

Venkata frames the problem with figures from industry studies: large multinationals process millions of order transactions a year, discrepancies take two to three days to resolve on average, a meaningful share need heavy manual work, and companies spend hundreds of thousands of dollars a year on reconciliation. Supply chain complexity also raises coordination costs. None of that is surprising if you have ever chased a purchase order number through three ERPs.

## A ledger at the bottom, ordinary services on top

The architecture is layered. The base is a Hyperledger Fabric network in which each key supply chain participant runs as an organisation, using Fabric's channels to keep data private between participants. Smart contracts, written as chaincode in Go, hold the core business logic and automate order validation and reconciliation. That is the Go part of the story.

Above the ledger sits a fairly conventional enterprise stack: Spring Boot microservices for business logic and API exposure, Apache Kafka carrying events between modules, and a GraphQL API for flexible queries. Deployment is on AWS, with EKS for container orchestration, multi-AZ RDS for persistence with automated failover, and ElastiCache to take read load off the database.

He gives per-component performance figures, headlined by throughput of up to 2,800 transactions per second at around half a second of latency across organisations, plus numbers for chaincode execution, Kafka event latency and GraphQL query times.

## Security comes from the ledger as much as the network

The security section stacks several layers. TLS 1.3 with perfect forward secrecy on the network. Authentication that combines Fabric's blockchain-native identity with a traditional PKI, with access requests validated by consensus and fully auditable. Multi-signature protocols for critical operations, requiring sign-off from designated validator nodes. And tamper-proof audit logs, which come naturally when the log is a ledger.

## What changes for the business

The results Venkata presents are the reason anyone would take on a blockchain project. By his account, automated smart contracts eliminated most manual documentation work, dispute resolution dropped from an average of 45 days to five, and order processing error rates fell from 5% to 0.1%. He also covers lower transaction costs, reduced working capital needs and less compliance verification effort, though some of those figures read as drawn from published studies rather than this single system, so check the slides for which is which.

He closes with next steps: AI and ML integration, IoT feeds, cross-chain interoperability and mobile apps.

## Who should watch

Architects in supply chain, logistics or procurement weighing a permissioned ledger against yet another integration hub, and Go developers curious what chaincode is used for in real enterprise designs. If you want to write Fabric chaincode, this is the why, not the how.

## Related Conf42 talks

- [Building Blockchains on the Go](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) by Luis Cardoza Bird, for the Go-side fundamentals.
- [Strengthening Supply Chains with information visibility and standardized collaborative forecasting](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) by Madhusudan S Vadigicherla, a non-blockchain take on shared supply chain data from the same conference.
- [Blockchain-Cloud Integration for incident response in payment networks](https://www.conf42.com/Incident_Management_2025_Sai_Krishna_Gurram_blockchain_payments_cloud) by Sai Krishna Gurram, another ledger design, this time for payments.

[Watch Venkata Anil Kumar Nilisetty's talk](https://www.conf42.com/Golang_2025_Venkata_Anil_Kumar_Nilisetty_blockchain_supply_order).

[Watch the talk on YouTube](https://youtu.be/8B6ErNZX7_M).

## Watch the talk

[Transforming Multi-Enterprise Supply Chains with Blockchain-Powered Order Reconciliation](https://www.conf42.com/Golang_2025_Venkata_Anil_Kumar_Nilisetty_blockchain_supply_order) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
