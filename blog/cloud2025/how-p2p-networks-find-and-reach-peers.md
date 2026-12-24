# How peer-to-peer networks find, route and reach their peers

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/how-p2p-networks-find-and-reach-peers

In short: Akim Mamedov of 1tab at Conf42 Cloud Native 2025 breaks P2P networks into protocols, discovery, transports and NAT traversal, with IPFS, Fluence and libp2p.

A peer-to-peer network is four hard problems wearing one name. At Conf42 Cloud Native 2025, Akim Mamedov, lead software engineer at 1tab, took P2P apart into application protocols, peer discovery, transports and NAT traversal, then showed how IPFS, the Fluence network and the libp2p toolkit put those pieces back together.

It is a foundations talk, about twenty minutes, aimed at engineers who have used BitTorrent but never had to think about how the swarm finds itself.

## Equal peers, direct connections

Akim starts with the contrast to client-server. A server sets the rules, the API and the permissions, and clients either comply or don't connect. In a P2P network every member is equal and any peer can connect to any other.

The second property is subtler: peers talk directly. If A knows B and B knows C, A can't use B as a proxy to reach C. A asks B for C's address, then opens its own connection. That one rule shapes everything that follows, because every peer now needs a way to learn addresses and a way to actually get packets through.

## Discovery and routing are the real work

A new peer is useless until it finds others. Akim describes two common approaches: broadcasting through the network that a new peer has appeared so others contact it, or connecting to a known bootstrap peer and asking for its list of closest participants.

Routing is the follow-on problem. Knowing that a peer exists isn't the same as knowing how to reach it, so implementations keep a routing table with a graph-like structure to find a path through intermediate peers.

Underneath sit the transports. TCP and UDP do most of the lifting, QUIC layers on UDP, and WebTransport and WebRTC matter when peers live in browsers and move video.

## NAT is why your laptop needs a relay

The most practical section is NAT traversal. Your laptop on home Wi-Fi sits behind a router, so public peers can't reach it. You could configure the router to accept inbound connections, but Akim notes that is difficult for many users. The common fix is a publicly reachable relay peer: the laptop keeps a long-lived connection to it, and other peers send traffic through the relay, which forwards packets without interacting with them. Anyone who has debugged a home-lab port forward will nod.

## Three systems, one toolkit

The examples make the theory concrete:

- **IPFS**, the InterPlanetary File System, stores and serves files, websites and data across peers. Content held by many peers can be downloaded from all of them at once, the same trick BitTorrent uses, and it gets around per-country limits that a single central provider might impose.
- **Fluence** distributes compute instead of storage. Providers offer compute power, clients submit work, and the Aqua language lets you specify the execution model and choose which peer runs which code. Akim's pitch is independence from a central provider that can change its terms, plus an open market of providers.
- **libp2p** is the foundation many modern protocols build on, with ready implementations of addressing, peer identity, discovery, routing, transports, secure channels and stream multiplexing. If you ever plan to build your own protocol, he recommends at least reading its introduction first.

## Who should watch

Backend and platform engineers curious about how decentralised storage and compute actually connect, and anyone evaluating IPFS or libp2p for a project. If you already know Kademlia tables and hole punching by heart, this one is a refresher.

## Related Conf42 talks

- Akilan Selvacoumar's [Peernet - an open p2p network standard/implementation](https://www.conf42.com/Golang_2022_Akilan_Selvacoumar_peernet_open_p2p) shows one team's P2P protocol in Go.
- Daniel Moya's [Decentralized Automation and RESTful Integration with Dimensigon](https://www.conf42.com/Cloud_Native_2025_Daniel_Moya_automation_decentralization_orchestration), from the same event, applies decentralisation to orchestration.
- Shyam Sreevalsan's [Why Decentralized Monitoring Matters](https://www.conf42.com/Observability_2024_Shyam_Sreevalsan_decentralized_monitoring_matters) takes the idea to observability.

[Watch Akim Mamedov's talk](https://www.conf42.com/Cloud_Native_2025_Akim_Mamedov_p2p_networks_decentralization)

[Watch the talk on YouTube](https://youtu.be/idJR53xQ9cQ).

## Watch the talk

[Decetralized P2P networks](https://www.conf42.com/Cloud_Native_2025_Akim_Mamedov_p2p_networks_decentralization) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
