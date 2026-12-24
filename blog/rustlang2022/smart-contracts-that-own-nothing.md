# Smart contracts under a kilobyte, and references to data that isn't there

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/smart-contracts-that-own-nothing

In short: Andrei Marinica (Elrond) at Conf42 Rustlang 2022 on a Rust smart contract framework where the VM owns the data and types are handles

Some of Elrond's smart contracts compile to 800 or 900 bytes of WebAssembly. Andrei Marinica, Core Team Software Developer at Elrond, explains at Conf42 Rustlang 2022 how the team's Rust framework gets there: the contract never touches its own big numbers, the VM does, and Rust's type system is bent far enough to give ownership semantics to data that lives somewhere else entirely.

He pitches it at Rust programmers rather than the blockchain crowd, and it shows: this is a talk about generics, macros and transmute, with a blockchain as the excuse.

## Why does contract size matter so much?

Elrond runs contracts as WebAssembly on Wasmer, under its own VM, Arwen. Contracts are stored on chain and JIT-compiled to machine code when run. Two costs follow: JIT compilation is not free when you want thousands of contract calls per second, and on-chain storage is expensive because every node replicates it. So bytecode size is a first-class goal, next to speed, and next to a third one he states bluntly from the slides: devs cannot be trusted to optimise this themselves. The framework has to do it.

## The contract is the recipe, the VM is the kitchen

The trick is to strip everything heavy out of the contract. Big-number arithmetic, crypto functions and memory allocation all live in the VM. The contract holds integer handles, asks the VM to add big int five to big int seven, and gets a handle back. Marinica said at Conf42 Rustlang 2022: "the smart contract never even sees these numbers." In his metaphor the contract is the recipe and the VM does the cooking.

Rust makes that bearable to program against, because operator overloading lets developers write a plus between two BigInt values as if they were local. When millions of dollars flow through the code, readable code is a safety feature.

## 300+ easy steps, grouped into six

His summary of three years of framework work: make it fast, make it pretty, make it testable, make it interoperable, make it composable, make it escape. Some highlights:

- **Contracts are traits.** The implementation is generated, so the same trait can compile to WebAssembly for the chain or to a plain library for unit and integration tests.
- **Proxies are generated too.** Calling another contract looks like calling a method, with the transaction plumbing hidden in an auto-generated proxy. The same proxies let off-chain code call contracts almost like a database query.
- **Modules caused stray endpoints.** Splitting a contract into modules via supertraits worked, but every endpoint in a crate was always exported, so including one module from a library dragged in callable endpoints you never meant to ship. The fix was serious metaprogramming: macros generate ABI generators per module, a meta crate calls them for the whole contract, and the wasm crate is generated from that ABI. Endpoints in modules you did not include never reach the binary.

## Three times they nearly broke Rust

**A fat Result.** Error handling with Result inflated bytecode with branches on every return. On a blockchain you want failures to crash immediately anyway, so contracts use a panicking error handler whose error type is the never type. A Result whose error can never exist compiles down to just the value, and he says that cut about 20% off some contracts.

**Vararg madness.** Endpoint argument loaders should hard-code each argument when there are no varargs and loop when there are, decided by type alone, because the macros cannot know. The solution is a compile-time fold over tuples nested inside tuples, as deep as needed, so each level can peek at what comes after it and every branch resolves during monomorphisation.

**Owning stuff that isn't there.** A ManagedVec of BigInt lives in the VM, so what should getting element i return? There is nothing in contract memory to point at. They built a ManagedRef type with a lifetime and, when it must behave like an ordinary reference, transmute it. Marinica said at Conf42 Rustlang 2022: "You can trick rust into thinking there's something there where there's nothing there, so you can work with reference to nothing." He calls it the closest they got to the limits of the language.

## Who should watch

Rust developers who enjoy type-level tricks, and anyone building a framework on top of WebAssembly where binary size is a cost. You do not need to care about blockchains; you do need to be comfortable with generics.

## Related Conf42 talks

- Michael Birch on [turning smart contracts into indexers with cross-compilation in Rust](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation) at Conf42 Rustlang 2023.
- Albert Groothedde on [a typesafe client for smart contracts](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts) at Conf42 JavaScript 2023.
- Tim McNamara on [getting the most from zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at the same event.

[Watch Andrei Marinica's talk](https://www.conf42.com/Rustlang_2022_Andrei_Marinica_blockchain_environment)

[Watch the talk on YouTube](https://youtu.be/GRX3OAWtLfo).

## Watch the talk

[Pushing Rust to the limit in a Blockchain Environment](https://www.conf42.com/Rustlang_2022_Andrei_Marinica_blockchain_environment) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
