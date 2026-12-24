# One Rust codebase, two jobs. Aurora's smart contract is also its indexer

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/aurora-smart-contract-doubles-as-indexer

In short: Michael Birch (Aurora Labs) at Conf42 Rustlang 2023 on traits, generics and conditional compilation that let one Rust codebase be a Wasm contract and an indexer

If your code can't do I/O without asking for it in the type signature, it can run anywhere you can supply the I/O. At Conf42 Rustlang 2023, [Michael Birch](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation), Senior Software Engineer at Aurora Labs, shows how Aurora compiles the same Rust business logic into a WebAssembly smart contract on NEAR and into a native indexer that serves a low-latency Ethereum RPC.

His takeaway is broader than blockchain: "you can write your business logic in a way that uses pure reusable code by abstracting away platform specific effects," Michael Birch said at Conf42 Rustlang 2023. He's been writing Rust since 2018, after functional programming in Scala, and the talk is aimed at blockchain developers, Rust experts and FP fans at once.

## Why a smart contract needs an indexer

He keeps the blockchain primer short. A blockchain is an append-only structure with immutable history, transactions run in a virtual machine and change global state, and a smart contract is a program for that VM. Users read state through an RPC, which is slow because it takes several network hops and only eventually consistent.

Indexers fix specific queries by keeping their own view of the state. His example is Etherscan listing every token an account holds, which the chain can't answer directly because the mapping is reversed: each token knows its holders, but nothing indexes tokens by holder. Since an indexer has to understand the contract's state anyway, contract and indexer are always coupled. So why not build them from one codebase? Less code to maintain, and an indexer that can simulate whole transactions off-chain.

## The Rust toolkit

Three pieces make it work:

- **Compilation targets.** `rustup target add wasm32-unknown-unknown`, then `cargo build --release --target wasm32-unknown-unknown`.
- **Conditional compilation.** `#[cfg(target_arch = "wasm32")]` picks per-target code, but it's verbose and awkward in an IDE, which usually shows one branch at a time. So keep it to the edges.
- **Type generics with trait bounds.** Define an `IO` trait with `read` and `write`, write `get_balance<I: IO>` against it, then implement `IO` once for Wasm (host functions) and once for native (a database).

## The functional programming idea underneath

Push environment-specific effects into traits, implement them only at the boundaries, and the core becomes pure. That buys three things. It's easier to test, because storage can be a HashMap in memory. It's easier to reason about, because a function without the `IO` bound can't be doing I/O, which he ties to the principle of least authority. And it's easier to reuse, which is the point of the talk.

## What Aurora actually does

Aurora is an Ethereum scaling solution: an EVM written in Rust, compiled to Wasm and deployed as a smart contract on NEAR. To work with Ethereum tooling such as MetaMask and Hardhat it has to expose the Ethereum RPC. A proxy translating Ethereum RPC calls into NEAR RPC calls would be slow, especially for heavy methods that simulate entire transactions. So Aurora runs the engine code itself as an indexer.

The open source aurora-engine code shows the pattern for real. `get_balance`, `set_balance` and `add_balance` are generic over `IO`. On Wasm, a field-less singleton `Runtime` struct implements `IO` by calling NEAR's storage host functions. On the indexer side, the struct holds a RocksDB handle plus extra state: full state history, because users can simulate against older blocks, and an in-memory transaction diff, so simulations don't write to the database. Reads check the diff first, then walk the database history backwards.

## Not just storage

The same trick covers other effects. Environment data such as block height, signer and time comes from host functions in the contract, and from the block being indexed (or defaults, for simulations) in the indexer. NEAR's cross-contract calls are asynchronous promises; the indexer can't simulate those, so it gets a no-op implementation, which works because most Aurora transactions stay inside the EVM. All of it composes into the big `submit` entry point, too large to duplicate. The payoff is RPC methods like `eth_estimateGas`, which sets up the environment, opens state at a chosen block and calls `submit` without copying any engine logic.

## Who should watch

Rust developers who target Wasm, blockchain engineers maintaining contracts and indexers separately, and anyone who wants a practical case for effect abstraction in Rust. He suggests the same pattern for web and mobile apps sharing a core, or embedded code shared with a hardware simulator.

## Related Conf42 talks

- Andrei Marinica on [a blockchain environment in Rust](https://www.conf42.com/Rustlang_2022_Andrei_Marinica_blockchain_environment) at Conf42 Rustlang 2022.
- Andrey Makarov on [WebAssembly for the web](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) at Conf42 Rustlang 2024.
- Joe Skeen on [falling in love with unit testing](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing), also at Conf42 Rustlang 2023.

[Watch Michael Birch's talk](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation)

[Watch the talk on YouTube](https://youtu.be/2keh5BniAes).

## Watch the talk

[Turning smart contracts into indexers with cross-compilation in Rust](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
