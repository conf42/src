# Keeping Hyperledger Fabric up when orderers, peers and certs fail

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/keeping-hyperledger-fabric-up-when-nodes-fail

In short: Umegbewe Nwebedu of Botanix Labs at Conf42 SRE 2025 on Raft vs BFT ordering, partitions, endorsement policies and cert expiry in Hyperledger Fabric.

A permissioned blockchain is a distributed system with extra paperwork, and it fails in the same boring ways: a node dies, the network splits, a certificate expires. At Conf42 SRE 2025, Umegbewe Nwebedu, an SRE at Botanix Labs who has spent three years running Hyperledger Fabric networks, walked through the patterns that keep a Fabric network available, from Raft clusters to endorsement policies that do not freeze the chain when one organization goes dark.

## Know the moving parts first

Fabric is a modular, permissioned framework for settings where participants are known: government, finance, supply chain. Peers host the ledger and the chaincode (smart contracts) that endorse transactions. The ordering service batches transactions into blocks. Certificate authorities issue identities. Peers keep each other in sync over a gossip protocol, and consensus is configurable: Raft, BFT or solo, with Kafka deprecated.

Nwebedu's baseline topology is two to three peers per organization for redundancy and three to five orderers in a Raft cluster. On Kubernetes, use anti-affinity so the pods do not all land on the same node, and spread nodes across failure domains: region, data center, rack.

## Raft forgives crashes, not liars

With Raft, one orderer leads and proposes batches; a block commits when a majority of followers acknowledge it. Lose the leader and a follower steps up. Three orderers survive one crash, five survive two. He warns against adding nodes without reason, since each one adds coordination overhead.

Raft only handles crash faults. If a node actively misbehaves, say by reordering transactions, you need Byzantine fault tolerance, which Fabric now offers as a BFT ordering service. The arithmetic is 3f + 1: tolerating one malicious node needs four orderers, two needs seven. It costs more resources and messages, and he notes it is still new in Fabric, so most deployments should only reach for it when participants genuinely do not trust each other.

## Partitions and the minority that waits

When orderers split, only the side with a Raft majority keeps producing blocks. The minority stops rather than forking, then catches up when the partition heals. Isolated peers stop receiving blocks and pull what they missed from healthy peers over gossip once connectivity returns. The design lesson is placement: distribute orderers so a majority survives losing any one region.

## Your endorsement policy can be the outage

This is the most useful section for anyone running Fabric. A policy that requires all three organizations to endorse means one org going offline stops transactions for everyone. A policy like "any two of three" keeps the network running. Other tuning tips: size blocks for your workload while watching latency, choose LevelDB for speed or CouchDB when you need rich queries, use channels to isolate workloads, tune Raft's tick interval, election tick and heartbeat for high-latency global deployments, and upgrade one node at a time.

His incident list is refreshingly unglamorous: orderer crashes Raft handles on its own, peers out of sync, strict endorsement policies freezing the network, chaincode containers panicking, proposal floods that need rate limits, and certificate expiry, which he says caused real trouble on a Fabric-based chain he worked on at Gala.

## Who should watch

Anyone operating Fabric or evaluating it, and SREs curious how classic consensus trade-offs show up in a ledger. It is practical and config-aware, with sample Raft and endorsement policy snippets. Monitoring advice is standard Prometheus plus Grafana, alerting on block production stalls, ledger height lag, Raft leader changes and certificate expiry.

## Related Conf42 talks

- Jugnu Misal on [incident management with blockchain](https://www.conf42.com/Cloud_Native_2025_Jugnu_Misal_incident_management_blockchain) at Conf42 Cloud Native 2025.
- Sai Krishna Gurram on [blockchain payments in the cloud](https://www.conf42.com/Incident_Management_2025_Sai_Krishna_Gurram_blockchain_payments_cloud).

[Watch Umegbewe Nwebedu's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Umegbewe_Nwebedu_reliability_patterns_permissioned)

[Watch the talk on YouTube](https://youtu.be/e7QDI44ahsE).

## Watch the talk

[Reliability Patterns in Permissioned Blockchain Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Umegbewe_Nwebedu_reliability_patterns_permissioned) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
