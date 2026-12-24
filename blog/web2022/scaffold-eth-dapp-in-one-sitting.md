# Scaffold-ETH takes a dApp from yarn chain to a public URL in one sitting

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/scaffold-eth-dapp-in-one-sitting

In short: Kevin Jones (NGINX) at Conf42 Web 3.0 2022 on building, testing and shipping an Ethereum dApp with Scaffold-ETH, Hardhat and a self-adapting React UI

The hard part of a first Ethereum project is usually the plumbing, not the Solidity. At Conf42 Web 3.0 2022, Kevin Jones of NGINX, who is also a developer advocate for Scaffold-ETH, [live-codes a smart contract](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth) from a hello-world to a pay-to-write contract with an owner-only withdraw, deploys it to a testnet, verifies it on Etherscan and pushes the front end to a public URL, all in one session.

It is a hands-on beginner talk, and a good one: about five minutes of web1-to-web3 context, then mostly terminal and browser.

## What do you need before you start?

Git, Node.js 16 or newer, and a current Yarn. Scaffold-ETH bundles the rest: Hardhat as a local Ethereum Virtual Machine with play ether, React for the front end, and the Solidity compiler, which also generates the contract's ABI and injects it into the front end so you never wire that up by hand.

The workflow is three terminals (Kevin runs them in tmux):

- `yarn chain` starts the local Hardhat chain.
- `yarn start` starts the React app on localhost:3000.
- `yarn deploy` compiles and ships your contract to the chain; `yarn deploy --reset` forces a fresh copy.

## The UI writes itself

The detail that sells the tool is the Debug Contracts tab. It reads your contract and renders a form for every variable and function. Kevin removes `payable` from a function, redeploys, and the value field disappears; he puts it back and it returns. As he put it at Conf42 Web 3.0 2022, "the UI is adapting based on our smart contract so that we can test it."

The app also ships a burner wallet. Every new incognito window gets a fresh identity, which makes testing access control as easy as opening a second window, and a faucet button tops it up from Hardhat.

## From janky access control to Ownable

The live-coding follows a sensible arc:

1. **Hard-coded boss.** A `require` that `msg.sender` equals a pasted address. It works, and Kevin calls it janky.
2. **OpenZeppelin Ownable.** Inherit the standard contract instead, and the UI immediately grows `owner`, `transferOwnership` and `renounceOwnership`. One gotcha: Hardhat deploys from the first of its 20 built-in accounts, so the contract is owned by a Hardhat key until you call `transferOwnership` in the deploy script.
3. **Pay to write.** A `price` in ether and a `require` on `msg.value`. The UI's conversion button handles the ether-to-wei maths (ten to the 18th), which trips up everyone once.
4. **Get the money out.** Without a withdraw function the balance is a black hole. He adds one that uses `call` to send the contract's balance to the sender, guarded by the `onlyOwner` modifier. His summary of the result: "now we have this vending machine that's kind of in the cloud."

## Shipping it

For a real network you want your own deployer key, not one everybody's Hardhat has: `yarn generate` creates a mnemonic-based account and `yarn account` shows its QR code, which he funds with Goerli testnet ether from a phone wallet. Change the network in `App.jsx`, run `yarn deploy --network goerli`, then `yarn verify` so the source shows up on Etherscan with the green check mark. Finally `yarn build` and `yarn surge` (or `yarn ipfs`) publish the front end.

The demo even fails once in a useful way: a withdraw from MetaMask errors with an unpredictable gas limit because ownership had moved. He transfers ownership back and drains the contract, which is a better lesson in `onlyOwner` than any slide.

## Who should watch, and what next

JavaScript and React developers curious about Ethereum who want the whole loop once, end to end. Experienced Solidity devs can skip it. Kevin's next steps are Solidity by Example and the challenges on SpeedRunEthereum.com (an NFT, a staking app, a token vendor, a dice game), which lead into the BuidlGuidl. Goerli has since been retired, so pick a current testnet when you follow along.

## Related Conf42 talks

- Jay McCarthy on [breaking into blockchain development with JavaScript](https://www.conf42.com/JavaScript_2021_Jay_McCarthy_Blockchain_Development) at Conf42 JavaScript 2021.
- Albert Groothedde on [a typesafe client for smart contracts](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts) at Conf42 JavaScript 2023.
- Michael Birch on [turning smart contracts into indexers with cross-compilation in Rust](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation).

[Watch Kevin Jones's talk](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth)

[Watch the talk on YouTube](https://youtu.be/avuPa3ldmCc).

## Watch the talk

[Build on Ethereum Quickly and Easily with Scaffold-ETH](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth) at Conf42 Web 3.0 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
