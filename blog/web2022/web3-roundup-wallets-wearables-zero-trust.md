# Conf42 Web 3.0 2022: smart contracts, leaky wristbands and zero trust

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/web3-roundup-wallets-wearables-zero-trust

In short: Conf42 Web 3.0 2022 roundup: crypto payments, Scaffold-ETH, the Zenroom crypto VM, Bluetooth LE attacks on wearables and zero trust for IoT

Conf42 Web 3.0 2022 went out online on December 15, 2022, with a compact programme of five talks. Short did not mean narrow. The day covered a business case for taking crypto payments, a hands-on Ethereum build, a cryptographic virtual machine for blockchain interoperability, and two security talks about the devices at the edge of all this: fitness bands and IoT fleets. The common thread was trust. Who holds the keys, who can read the data, and what you have to verify before you let anything talk to your contract, your phone or your cloud.

All five talks are on the [Conf42 Web 3.0 2022 event page](https://www.conf42.com/web2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAsTNAFYvtqkH_XmSk-p1MV).

## Should a normal business take crypto?

[Filipe Castro](https://www.conf42.com/Web_30_2022_Filipe_Castro_cryptocurrency_confidence), founder and special projects director at Utrust, made the merchant's case. He separated the many things people call digital assets: Bitcoin and Ether with volatile prices, stablecoins such as USDC and USDT pegged to a fixed value, and the different issuer risks behind each. His numbers: almost 32% of SMEs in the US already accept cryptocurrency, and the ones that added it saw transaction volume grow by more than 100% in some cases. "Adding cryptocurrency as a means of payment will no longer be optional, but the status quo," Filipe Castro said at Conf42 Web 3.0 2022. Utrust's pitch, since this was a vendor talk, is a gateway that settles in fiat in the merchant's bank account, so the shop never holds the volatility, plus AML screening of the wallets on the other side.

## How fast can you ship a smart contract?

[Kevin Jones](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth), senior product manager at NGINX, did the live-coding slot with Scaffold-ETH. He started with the warnings every Web3 newcomer needs: everything on chain is a transaction, everything is public, so keep sensitive data off it and optimise, because every call costs gas. Then he built a contract, handed its ownership to his own address instead of a hard-coded one, made people pay to update its state, and noticed the obvious bug, that the money had nowhere to go. A withdraw function fixed the black hole. The rest of the talk covered the practical last mile: deploying to a testnet, verifying the contract, wiring the front end and connecting through MetaMask.

## Can blockchains talk to each other?

[Andrea D'Intino](https://www.conf42.com/Web_30_2022_Andrea_DIntino_zenroom_cryptographic_vm_blockchain_interop), co-founder of Forkbomb, showed Zenroom, a small cryptographic virtual machine that signs and verifies for Ethereum, Bitcoin and more, and does the heavier maths too, zero-knowledge proofs and multi-signatures for verifiable credentials included. Its most unusual feature is the language. Zenroom scripts are written in an English-like domain-specific language inspired by BDD and Gherkin, meant to be read by people who don't program. He also showed Zenswarm, a swarm of blockchain oracles built within the European Blockchain Services Infrastructure (EBSI) project, which moves data between chains or feeds a chain with data from the internet. All of it is open source.

## Your fitness band trusts every app on your phone

The most uncomfortable demo of the day came from [Meghana Rao and Ananya M Gowda](https://www.conf42.com/Web_30_2022_Meghana_Rao_Ananya_M_Gowda_bluetooth_mobile_wearables_ecosystems) of Deep Armor. They walked through the wearable ecosystem (device, phone, protocols, cloud backend) and how Bluetooth Low Energy pairing and its AES-128 link encryption are supposed to keep it safe. Then they attacked a Mi Band from the phone side. The root cause, in their words, is app trust: any Android or iOS app with the Bluetooth and Bluetooth admin permissions can read or rewrite the band's data, heart rate and step count included, just like the legitimate companion app. Encryption on the radio link does nothing against a malicious app sitting next to the good one. Their recommendations covered the whole chain, from the band's firmware to the mobile app and the cloud.

## Zero trust, applied to things

[Syed Rehan](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot), senior global IoT developer evangelist at AWS, brought zero trust to device fleets. He went through the NIST and NCSC zero trust principles, then mapped them to devices: a unique identity and credential per device, the full identity lifecycle, least-privilege policies, devices that can keep working offline, and lean data enriched in the cloud. The demo used AWS IoT Core policies, AWS IoT Greengrass and the device client, then AWS IoT Device Defender: its audit flags overly permissive policies and can run a mitigation action, and its detect profiles can use machine learning instead of hand-set thresholds. AWS Security Hub pulled the findings into one view.

Read together, the two security talks are the useful counterweight to the rest of the day. A smart contract can be perfectly verified and still be fed by a phone that any app can talk to, or by a device whose policy lets it do anything.

## Sponsors

Thanks to gold sponsor [Globant](https://bit.ly/3pYFWRA), and to the community and media partners who helped spread the word: [Amazon Web Services](https://aws.amazon.com/), [NowNodes](https://nownodes.io/), [Manning Publications](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [Forte Group](https://fortegrp.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv) and [Dev It Jobs](https://devitjobs.uk/).

Conf42 Web 3.0 2022 was a one-off, so the five recordings are the whole set. If the wristband demo made you look at your phone's Bluetooth permissions, it did its job.
