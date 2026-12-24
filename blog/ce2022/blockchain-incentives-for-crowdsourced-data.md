# Why a startup might pay its data collectors in tokens

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/blockchain-incentives-for-crowdsourced-data

In short: Ignas Galvelis (Sky) at Conf42 Chaos Engineering 2022 on using blockchain incentives, ordering and on-chain governance to crowdsource data

Google gets its data handed to it in a convenient format; a startup has to go and fetch it. At Conf42 Chaos Engineering 2022, [Ignas Galvelis](https://www.conf42.com/Chaos_Engineering_2022_Ignas_Galvelis_application_for_blockchain_in_crowdsourcing_data), Software Developer at Sky, argues that a crowd, paid in tokens and coordinated on a blockchain, can collect and analyse data that a small team never could, and gives a quick tour of which chains suit the job.

Expect an introduction. It is a conceptual walk through blockchain properties and trade-offs, with no code or architecture, and it sits at the edge of a chaos engineering lineup: the resilience here is about a data supply that survives a messy world.

## Why is data sourcing hard for small teams?

He opens with a world that won't hold still: companies rise and fold, governments and policies change, and new data sources keep appearing, each with its own format, language and legal regime. He cites 2.5 quintillion bytes generated every day. Some data also resists quantification, which hurts when, say, building an inflation figure means knowing a product's category, units and currency.

Ignas Galvelis said at Conf42 Chaos Engineering 2022: "If you are the scale of Google, everyone will try to serve you."

A startup gets no such help. Organisations guard their data silos, add scraping protection and reshuffle their UIs to break scrapers. His point is that none of that works against a crowd, because a human can always read what the site shows a customer and write it down in a usable form.

## What does a crowd add?

Four things, in his framing. Collection scales with the number of contributors, as long as the incentive works. Humans get around quantification resistance. Analysis can be crowdsourced too, so a small company doesn't need to hire every specialist up front; experts do a small piece of work and share in the result. And a crowd can report offline events as they happen, before they show up online.

## Where does the blockchain come in?

He goes through what blockchains are good at and maps three of those onto crowdsourcing:

- **Incentives**: reward contributions with a token, ideally one that appreciates, and let people trade it for money.
- **Ordering**: transactions in a block are ordered, so it is easy to prove who submitted a piece of data or work first and reward the pioneer.
- **On-chain governance**: votes are provable, which is how DAOs run. The catch he flags is that blockchain voting is public; private voting needs something like zero-knowledge proofs.

He is just as clear on the weak spots. Large, queryable data doesn't fit on a chain, since every node keeps a copy, so most projects lean on centralised storage or something like Filecoin. Changes are expensive because history is kept. And Vitalik Buterin's trilemma applies: of decentralised, scalable and secure, pick two.

## How decentralised is decentralised?

He reaches for the Nakamoto coefficient, which counts how many entities across mining, clients, developers, exchanges, nodes and ownership would need to collude to control a chain. His figures put Avalanche at 26, Solana at 19 and Polygon at 2, with Bitcoin highest, even though a handful of large mining pools could in principle attempt a 51% attack. His argument for why they don't is economic: the attack would crash the price of what they mine.

## Which chain, then?

A short buyer's guide follows. Ethereum has the best documentation and community, sets Solidity as the standard, and is expensive to transact on. Binance Smart Chain is a cheaper Ethereum fork that is more centralised. Solana is fast and has been knocked over by denial-of-service attacks. Cardano, his favourite, writes peer-reviewed papers before code and uses mathematical proofs, at the cost of congestion when its first popular exchange launched. Chainlink provides the oracles that let smart contracts query the outside world.

His worked example is Crowdflation, an open-source project building a decentralised autonomous organisation that crowdsources prices into an alternative inflation index, paying participants in a token. For learning, he points to Emurgo's courses and Buildspace.

## Who should watch

Engineers curious about where crowdsourcing and blockchain actually fit together, and anyone who wants a compact overview of chain trade-offs as they stood in early 2022. If you want implementation detail or failure-injection content, look elsewhere on the lineup.

## Related Conf42 talks

- Kevin Jones on [building on Ethereum with scaffold-eth](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth) at Conf42 Web 3.0 2022.
- Albert Groothedde on [JavaScript clients for smart contracts](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts) at Conf42 JavaScript 2023.
- Filipe Castro on [cryptocurrency confidence](https://www.conf42.com/Web_30_2022_Filipe_Castro_cryptocurrency_confidence) at Conf42 Web 3.0 2022.

[Watch the talk on YouTube](https://youtu.be/BKbTRMr2Ohk).

## Watch the talk

[Application for Blockchain in Crowdsourcing Data](https://www.conf42.com/Chaos_Engineering_2022_Ignas_Galvelis_application_for_blockchain_in_crowdsourcing_data) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
