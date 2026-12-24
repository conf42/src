# Peernet makes UDP act like TCP, in pure Go

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/peernet-p2p-udt-pure-go

In short: Akilan Selvacoumar (Peernet) at Conf42 Golang 2022 on a pure-Go p2p file-sharing protocol with NAT hole punching, decentralized search and UDT

Peernet is a peer-to-peer file-sharing protocol written entirely in Go, and its most interesting trick is moving the transport layer's job into the application. At Conf42 Golang 2022, Akilan Selvacoumar, a core developer at Peernet, toured the protocol's design: per-peer blockchains for metadata, NAT traversal, keyword search without a central index, a content-addressed file store, and a pure-Go implementation of UDT for reliable transfers over UDP.

It is a project tour from the people building it, ending with a live demo of the command-line client and a call for contributors.

## Why pure Go?

Portability. One static binary runs on Windows, Linux, an Android phone or RISC-V, with zero configuration. The core library ships inside the command-line binary, and anything else, including Peernet's own (proprietary, Windows-only at the time) browser app, talks to it over a local REST API. Go developers can also import the packages directly.

## A blockchain that is allowed to shrink

Each peer keeps its own blockchain holding file metadata and profile information, and shares it with other peers, so search can look up who has what. "I like to think of blockchain as a fancy link list," Akilan Selvacoumar said at Conf42 Golang 2022.

The unusual part is that it is mutable. Delete a file and its entry goes away; the chain gets a new version number, which propagates to the network within about a minute. The whole network ends up as a forest of small per-peer chains rather than one global ledger.

## The packet is designed to look like nothing

The design goals read like a security checklist: handshake on the first packet, no eavesdropping or spoofing, no forged messages from a peer pretending to be another, detect tampering and bit flips, keep packets small. Each packet carries a random number against replay attacks, a protocol version, a command, a sequence number, the payload size, and random padding so a router cannot fingerprint Peernet by packet size.

Most commands are encrypted with Salsa20. File transfers, at the time of the talk, were not: encrypting every one of thousands of small packets cost too much CPU, and he lists that as an open problem the team was still working on.

## Finding peers behind NAT

Discovery starts centralized and stops there. A new node bootstraps from root peers (Peernet ran some, but a private network can use a box in your house), then nodes swap peer lists. On a LAN it uses IPv4 broadcast and IPv6 multicast.

To get through NAT it tries UPnP first, asking the router to open and map a port, which only works if the router supports it and someone left it on. Otherwise it falls back to UDP hole punching via a rendezvous node, the same technique WebRTC relies on. Being UDP-native is what makes this easy.

## Search without Google

Decentralized search is deliberately simple. On upload, the file name is split on spaces, dashes and underscores into words, and each word becomes an index pointing at the file's hash. A search query is lowercased and stripped the same way, matched against the index table, and the hashes are resolved to metadata via the blockchains. Files themselves live in the warehouse: content-addressed by hash, deduplicated, and seekable, so a peer can serve just part of a file.

## UDT: congestion control you can edit

The backbone of file transfer is UDT, which makes UDP reliable with acknowledgements, negative acknowledgements and congestion control, all in user space. "We want UDP to act like TCP," Akilan Selvacoumar said at Conf42 Golang 2022. Living in the application layer means the team can tune packet and window sizes per connection, for example sending bigger packets to nearby peers, without touching the kernel, and the same code runs on every platform. He believes Peernet was the only project running UDT fully in pure Go.

The demo shows `go build` on the command-line repo, the status command listing nodes by public IP, and a probe file transfer command that measures speed and verifies the transfer by hash.

## Who should watch

Networking-curious Go developers, anyone who has fought NAT, and people looking for an open-source p2p codebase to contribute to. His suggested extensions include a decentralized game engine loading maps from the nearest peer and better, ranked search.

## Related Conf42 talks

- Sean DuBois on [WebRTC, the secret power Go has](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) at Conf42 Golang 2021.
- Akim Mamedov on [decentralized P2P networks](https://www.conf42.com/Cloud_Native_2025_Akim_Mamedov_p2p_networks_decentralization) at Conf42 Cloud Native 2025.

[Watch Akilan Selvacoumar's talk](https://www.conf42.com/Golang_2022_Akilan_Selvacoumar_peernet_open_p2p)

[Watch the talk on YouTube](https://youtu.be/kwAwfkh4vOA).

## Watch the talk

[Peernet - an open p2p network standard/implementation](https://www.conf42.com/Golang_2022_Akilan_Selvacoumar_peernet_open_p2p) at Conf42 Golang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
