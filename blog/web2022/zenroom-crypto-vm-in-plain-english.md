# Zenroom signs Ethereum and Bitcoin transactions from plain-English scripts

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/zenroom-crypto-vm-in-plain-english

In short: Andrea D'Intino (Forkbomb) at Conf42 Web 3.0 2022 on Zenroom, a deterministic crypto VM scripted in English-like Zencode for multi-chain interop

A one-megabyte virtual machine that does ECDSA, zero-knowledge proofs and post-quantum signatures, and that you program in sentences. At Conf42 Web 3.0 2022, Andrea D'Intino, co-founder of Forkbomb, gives [a quick, demo-driven tour of Zenroom](https://www.conf42.com/Web_30_2022_Andrea_DIntino_zenroom_cryptographic_vm_blockchain_interop) and the open source stack around it, from browser-side signing to blockchain oracles.

It is a short talk, almost entirely live in the browser, and it moves fast.

## What is Zenroom, physically?

Zenroom is written in C, so it builds for servers on every architecture, as libraries for Android and iOS, and as a WebAssembly module packaged on npm for the browser and Node.js. It even runs on small Cortex-M chips. The binary is around a megabyte and a computation needs roughly 500 KB of RAM.

The property Andrea stresses most is determinism. As he said at Conf42 Web 3.0 2022: "It's fully deterministic, meaning that given the same inputs, you will get the same output on any platform you run it on, which is crucial for a blockchain virtual machine."

## What can it compute?

The crypto menu is long:

- Signatures: ECDSA (as used by Bitcoin and Ethereum), EdDSA, Schnorr.
- Post-quantum: Dilithium signatures, one of the algorithms picked in the NIST competition, plus Kyber for key exchange.
- Hashes and key derivation: SHA-256, PBKDF, HMAC and more.
- Advanced flows: zero-knowledge proofs including zk-SNARKs, multi-signatures and verifiable credentials.
- Blockchain interop: key generation, addresses and signed raw transactions for Ethereum and Bitcoin, with Hyperledger Fabric, Hyperledger Sawtooth, IOTA and Planetmint (a rewrite of BigchainDB) also covered.

## Smart contracts in Given, When, Then

The most interesting feature is Zencode, the English-like language inspired by BDD and Gherkin, which he says is designed to be read and written by people with no programming background. A script has three phases: Given loads data and is strictly read-only, When does all the computation, Then formats and prints the output.

In the Apiroom online playground he runs a cookbook example: load a keyring, a string nested in a JSON object and an array of strings, sign both with ECDSA, print the results. The output footer reports the Zenroom version, git commit, loaded curves, memory use and execution time, and every run in the browser takes between 30 and 40 milliseconds with the same memory footprint. That is the WASM build doing real signing client-side.

The obvious application, in Andrea's words, is a browser-based multi-blockchain wallet: think MetaMask that also speaks Bitcoin and Fabric, running in a browser or a PWA, and with small changes in React Native or on a backend.

## Oracles, storage and a DID method

The rest of the tour covers Forkbomb's ecosystem, all open source:

- **Zenswarm**, built for the European Blockchain Services Infrastructure (EBSI): a swarm of blockchain oracles that wrap a Zenroom microservice in a Node.js app. An oracle listens to a chain, an event triggers a Zencode contract, and the oracle replies, either bridging to another chain or feeding the chain data from the internet. A dashboard monitors each oracle.
- **Distributed storage**: a Tarantool-based key-value store for caching and sharding, where both storing and retrieval follow policies coded in the application.
- **A W3C DID method**: first built so oracles could announce themselves to the network, and being generalised to people, services and objects. DID documents embed public keys for every signature scheme Zenroom supports, Dilithium included, and are anchored on a blockchain so their validity can be checked at any time.

## Who should watch

Developers who need cryptography or multi-chain signing in places where a full crypto library is awkward: the browser, mobile, embedded chips, or a team where not everyone writes code. Do not expect a close look at any single primitive; it is a capability tour with live proof that it runs.

## Related Conf42 talks

- Kevin Jones on [building on Ethereum with Scaffold-ETH](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth), at the same event.
- Luis Cardoza Bird on [building blockchains in Go](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) at Conf42 Golang 2021.
- Michael Birch on [turning smart contracts into indexers with cross-compilation in Rust](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation).

[Watch Andrea D'Intino's talk](https://www.conf42.com/Web_30_2022_Andrea_DIntino_zenroom_cryptographic_vm_blockchain_interop)

[Watch the talk on YouTube](https://youtu.be/cjkQeoQKxsM).

## Watch the talk

[Zenroom: cryptographic VM for blockchain interop](https://www.conf42.com/Web_30_2022_Andrea_DIntino_zenroom_cryptographic_vm_blockchain_interop) at Conf42 Web 3.0 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
