# A crypto checkout where the merchant never touches crypto

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/crypto-checkout-that-settles-in-fiat

In short: Filipe Castro (Utrust) at Conf42 Web 3.0 2022 on accepting crypto payments at checkout while settling in fiat, with no volatility risk for the merchant

The most practical idea in crypto payments is that the merchant never has to hold any crypto. At Conf42 Web 3.0 2022, Filipe Castro, founder and special projects director at Utrust, [makes the case](https://www.conf42.com/Web_30_2022_Filipe_Castro_cryptocurrency_confidence) for a payment gateway that takes Bitcoin, Ethereum or stablecoins from the buyer and drops fiat into the merchant's bank account, so the shop gets the new customers without the price chart.

Honest scope up front: this is a vendor talk. The first half is a short primer on what makes digital assets different, the second half is the pitch for Utrust's gateway (which he mentions was about to be renamed xMoney). It is short, and it is clear about what it is selling.

## What actually changes when value moves on a blockchain?

Filipe's framing is that your home banking app shows you a representation of money, while a blockchain transfer is the money itself moving between two parties, closer to handing over cash than sending a request to a bank. That is why self-custody matters, and why he reaches for the old line: "not your keys, not your crypto."

He is careful not to lump everything together. Bitcoin and Ethereum float; USDC and USDT are stablecoins pegged one to one to the US dollar ("not all the times", he adds, and wisely leaves that for another talk). Issuer risk matters for stablecoins the same way it matters when comparing a US dollar with a Venezuelan bolivar. He sketches the narrative arc Bitcoin went through, from payments to speculation to inflation hedge to store of value, and expects central bank digital currencies to arrive as hybrids of centralised and decentralised parts.

## Why would a merchant bother?

His answer is the audience: young, digital-native buyers who already hold crypto. The numbers he puts up come from third-party studies cited in his deck: nearly 32% of US small businesses accepting cryptocurrency, merchant transaction volume up 100% in a year, and an average ROI of 327% for merchants who accept crypto. They are presented without much methodology, so treat them as the industry's own optimism rather than settled data.

The more interesting argument is about intermediaries. Plenty of people already pay with crypto, he points out, just through linked cards that convert to fiat behind the scenes, so the buyer pays a conversion fee and the merchant pays card rails on top. Cut out layers and you cut costs.

## How does the gateway work?

The pitch is a crypto-to-bank gateway that works at checkout or through invoicing:

- The buyer pays from any wallet, with no ecosystem lock-in.
- The merchant is settled in fiat, so volatility is Utrust's problem, not theirs.
- No chargebacks, and blockchain screening for anti-money-laundering checks.
- Plugins for the common e-commerce platforms, plus an API for custom integrations, with no blockchain expertise needed on the merchant side.

On pricing, his words: "Merchants only pay 1% of any transacted volume."

## The float trick, run in reverse

The sharpest bit of the talk is about float. Legacy processors, Filipe says, earn on the money in transit between the buyer paying and the merchant being paid: "these funds in transit can be used and reinvested to generate additional revenue." His proposal is to pass that yield to the merchant instead, which in principle can push the effective processing fee towards zero, or past it. It is optional, and he presents it as a fairer version of a model that already exists, not a new invention. Whether the economics hold up is a question for your finance team, but it is a neat example of how the payment rail shapes the business model.

## Who should watch

E-commerce and payments engineers who get asked whether the shop can take crypto and want the merchant-side view in under 15 minutes. If you want to know how stablecoins hold their peg or how settlement works under the hood, this is not that talk; it stays at the product level.

## Related Conf42 talks

- Murtuza J Merchant on [stablecoins as cloud-native payment infrastructure](https://www.conf42.com/Cloud_Native_2026_Murtuza_J_Merchant_stablecoins_payment) at Conf42 Cloud Native 2026.
- Sai Krishna Gurram on [blockchain-cloud integration for incident response in payment networks](https://www.conf42.com/Incident_Management_2025_Sai_Krishna_Gurram_blockchain_payments_cloud).
- Kevin Jones on [building on Ethereum with Scaffold-ETH](https://www.conf42.com/Web_30_2022_Kevin_Jones_build_ethereum_easily_scaffoldeth), at the same event.

[Watch Filipe Castro's talk](https://www.conf42.com/Web_30_2022_Filipe_Castro_cryptocurrency_confidence)

[Watch the talk on YouTube](https://youtu.be/EQyN5URz7ak).

## Watch the talk

[Accepting cryptocurrency with confidence today](https://www.conf42.com/Web_30_2022_Filipe_Castro_cryptocurrency_confidence) at Conf42 Web 3.0 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
