# A blockchain is a linked list with hashes, so build one over gRPC

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/toy-blockchain-go-grpc-streaming

In short: Luis Cardoza Bird (DEVotion) at Conf42 Golang 2021 on building a toy blockchain in Go and serving it over gRPC with a streaming endpoint

Strip away the white papers and a blockchain is a list of blocks where each one carries the hash of the one before it. At Conf42 Golang 2021, Luis Cardoza Bird, founder of DEVotion, a mobile and Go developer active in GDG and JUG Nicaragua, took that minimal definition and [live-coded a small blockchain in Go](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains), exposed through a gRPC service with a unary call to add blocks and a server-streaming call that sends the chain to a client.

It is a hands-on beginner session: no consensus, no peers, no mining, one server holding one chain in memory. As a first project for protobuf and gRPC streaming in Go, it is a tidy one, and the code is on GitHub as BlockchainsOnTheGo.

## What is in a block?

His model has three fields per block: the data, the previous block's hash, and the block's own hash computed from the two. The first block, the genesis block, has no predecessor, so it gets a hard-coded value. Luis Cardoza Bird said at Conf42 Golang 2021: "These three components are needed to build a single block, just a block, not a blockchain."

The property he leans on is that each block depends on the previous one: move block 1002 into another position and its previous-hash no longer matches, so the chain is visibly broken. In the talk he describes the hash step as encryption and mentions RSA, PBKDF and Argon2 as options; the code itself uses SHA-256, which is a hash function, and that is what the integrity check actually needs. Worth knowing before you repeat the slide in a design review.

He also draws the line between a chain and a database: a blockchain stores information in a deliberately simple structure, fine for small records such as credentials, while a database handles the richer querying you would normally want.

## Why Go, and why gRPC?

The Go pitch is the usual one, said with conviction: a low learning curve, a compiler that cross-builds for Windows, Linux and macOS on 32 and 64 bits, static strong typing, and goroutines.

For gRPC he sums it up as HTTP/2 plus remote procedure calls plus protocol buffers, against the REST habit of HTTP/1.1 and JSON. His four selling points are a faster HTTP/2 connection, a framework that is easy to understand, services that can be rearranged without big client or server changes, and protobuf making testing and inspection easier. He also corrects a common assumption: the g in gRPC changes from release to release (good, great, genius), and in his telling it never stands for Google.

## How is the service built?

The walkthrough runs in four files.

- **The proto**: a `Block` message (previous hash, data, hash), request and response messages, an empty `ChainRequest` to play the role of a GET, and a `Blockchain` service with three RPCs: `AddBlock`, a server-streaming call that sends the chain block by block, and a plain call that returns it as a repeated field. A small `generate.sh` runs `protoc` with the Go gRPC plugin. His warning about the generated `blockchain.pb.go`: edit it and the next generate run wipes your changes.
- **The chainer package**: `Block` and `Blockchain` structs, `getHash` (SHA-256 over previous hash plus data, hex-encoded), `makeBlock`, `makeBlockchain` to seed the genesis block, and `appendBlock`, which takes the last block's hash and appends a new one. He points out the package is reusable as is.
- **The server**: listen on TCP port 8004, create a `grpc.NewServer`, wrap the chain in a server struct and register it. `AddBlock` appends and returns the hash; the streaming method ranges over the blocks and sends one a second, the sleep added so the stream is easy to watch.
- **The client**: two flags, `-start` to add a block every second with the current time as data, and `-stream` to receive the chain and print previous hash, data and hash until it hits end of file.

Run both and you watch new hashes appear on one side and the chain stream past on the other.

## Who should watch

Go developers who want a small, end-to-end gRPC example with server streaming and a data structure more interesting than a to-do list. If you are after distributed ledgers, consensus algorithms or smart contracts, this is not that talk; it is a linked list taught to speak protobuf.

## Related Conf42 talks

- Mahendra Bagul on [KinD, the NGINX Ingress Controller and a secured gRPC server](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server) at Conf42 Golang 2021.
- Venkata Anil Kumar Nilisetty on [blockchain for supply orders](https://www.conf42.com/Golang_2025_Venkata_Anil_Kumar_Nilisetty_blockchain_supply_order) at Conf42 Golang 2025.
- Aditya Mattos on [gRPC for fast, scalable APIs](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.

[Watch Luis Cardoza Bird's talk](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains)

[Watch the talk on YouTube](https://youtu.be/HARyWxc6TZg).

## Watch the talk

[Building Blockchains on the Go](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
