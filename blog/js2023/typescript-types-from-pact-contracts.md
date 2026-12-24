# Treat a smart contract like a database schema and generate the client

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/typescript-types-from-pact-contracts

In short: Albert Groothedde (Kadena) at Conf42 JavaScript 2023 on parsing Pact smart contracts into TypeScript definitions for a typesafe transaction builder

Prisma reads your database tables and hands you a typesafe client. Albert Groothedde, architect on the developer experience squad at Kadena, wants the same thing for smart contracts. At Conf42 JavaScript 2023 he shows how `@kadena/client` parses contracts written in Pact and generates TypeScript definitions, so front-end code gets autocompletion and type checking for blockchain calls instead of hand-written JSON.

## What is a smart contract, for a JavaScript developer?

Groothedde's framing will feel familiar to anyone who has written a REST API: a smart contract is a piece of code stored on a decentralised platform, holding a schema plus the functions allowed to touch it. His short version is "a set of secure, serverless functions that can interact with a database on a decentralized platform".

The running example is a streaming subscription. A `subscribe(account, months)` function writes a record keyed by account, then calls `coin.transfer` in a different contract to pay for those months. The `coin` module keeps a key-value table where the key is the account name and the value holds a balance and a guard, a function that returns true or false when its conditions are met. Lookups are by key, never by a `where` clause, which keeps them fast.

## Why Pact gives up loops on purpose

Pact is the contract language on Kadena, and it is Turing incomplete by design. Albert Groothedde said at Conf42 JavaScript 2023: "Turing incomplete means that there's no way to do recursion or loops, which actually makes the language a lot more safe." No infinite loops, no stack overflows from runaway recursion; you map over the items you have and that's it.

The payoff is formal verification through model checking. His example is the `transfer` function's conserve-mass property: summed across the table, balances must net to zero, so no function can print money into the system or quietly remove it. If one could, the check fails.

Inside `transfer` the safety rails are visible. The sender can't also be the receiver, both accounts must be valid, and the amount must be above zero, since a negative transfer would mean receiving money. The actual debit and credit sit inside `with-capability`, which works a bit like a callback in JavaScript: the code only runs if the sender signed for that `TRANSFER` capability with exactly those arguments. The transaction itself is JSON with two parts: the code, such as `(coin.transfer "albert" "john" 133.7)`, and the signers, each with a public key and a list of capabilities they sign for, followed by the signatures.

## Why a JavaScript client at all?

Because getting a transaction onto the chain is a lot of plumbing. Build it (write the Pact code, add the right capabilities, set network ID, chain ID and who pays gas), sign it with a wallet, submit it, then wait for it to be validated. `@kadena/client` wraps all of that. With the generated types in place, typing `coin.` in the editor lists every function in the module with its arguments, and adding a signer for the transfer capability is type checked too.

## From Pact source to TypeScript definitions

The middle of the talk is a detour through the wormhole into parser grammars, built up live: a number as a run of digits, then whitespace, then repeated numbers, then `+` and `-` operators turned into objects with a left side, a right side and an operator. Once you have seen that, the Pact parser reads naturally. A method is a parenthesised block whose kind is `defun`, followed by an atom stored as the name, an optional type rule (a colon plus an atom) stored as the return type, and a block of atom-plus-type pairs stored as parameters. Capabilities used through `with-capability` are extracted too, so the generator knows what a signer has to sign.

The parser output for `coin.transfer` is plain JSON (module name, functions, typed parameters, extracted capabilities), and the TypeScript definition is, in his words, basically a big string concatenation over it. Missing types become `any`. The abstract adds the design choice that makes this maintainable: the library is entirely type definitions, with no runtime code generation, so the generator can improve without breaking changes.

The recap lists four pieces: an expression builder for typesafe Pact expressions, a transaction builder for signers and metadata, signing utilities for wallets such as Chainweaver and WalletConnect, and a client that submits a transaction and listens until it is verified.

## Who should watch

TypeScript developers curious how codegen from a foreign language actually works, and anyone building front ends for Kadena. The parser section is the most portable part: the same approach works for any DSL you'd like typed.

## Related Conf42 talks

- Cesar Cordero Rodriguez on [building a Web3 web app with JavaScript and Python](https://www.conf42.com/JavaScript_2023_Cesar_Cordero_Rodriguez_develop_web3_webapp_python) at Conf42 JavaScript 2023.
- Jay McCarthy on [blockchain development](https://www.conf42.com/JavaScript_2021_Jay_McCarthy_Blockchain_Development) at Conf42 JavaScript 2021.
- Yagiz Nizipli on [a performant URL parser](https://www.conf42.com/JavaScript_2022_Yagiz_Nizipli_performant_url_parser) at Conf42 JavaScript 2022.

[Watch Albert Groothedde's talk](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts)

[Watch the talk on YouTube](https://youtu.be/xsDE1MY4ukg).

## Watch the talk

[Typesafe Client for Smart Contracts](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
