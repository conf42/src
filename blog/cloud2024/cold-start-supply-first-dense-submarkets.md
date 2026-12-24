# Cold-starting a social marketplace means supply first, one submarket at a time

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/cold-start-supply-first-dense-submarkets

In short: Igor Sedachev (Avito) at Conf42 Cloud Native 2024 on beating the marketplace cold start with incentives, stacked growth loops and dense submarkets

Most marketplaces die before they have a market. At Conf42 Cloud Native 2024, Igor Sedachev, Head of Seller Experience Product at Avito, gives a product strategy talk on the cold start problem in social marketplaces, the platforms that blend e-commerce with social media, and his recipe fits on one slide: find the right incentives, use them to start a flywheel, and grow density one submarket at a time.

Fair warning: there's no Kubernetes here. It's a product talk at a cloud conference, and a useful one for engineers who build platforms and want to know what the product side is worrying about.

## What is the cold start problem?

Igor uses the standard three maturity levels. Cold start: no supply, no demand, a chicken and egg problem and no liquidity. Growth: balancing your value proposition and incentive budget to outcompete other players. Dominance: more than 50% market share, capturing the remaining demand until saturation. You can't skip the first stage, and it's where most startups, new products and new features die.

## Why blend media and commerce at all?

His history lesson is short. Before the internet, a seller selling a microphone paid offline media for marketing and offline stores for distribution, and neither knew much about the audience. The internet swapped these for social media and online stores, and both started collecting preferences: what you like, what you bought, what you abandoned in the cart. A social marketplace combines both sets of preferences and both budgets: the seller's marketing spend and distribution spend can go to one company. Hence everyone drifting towards the middle, with media moving to performance-based pricing and e-commerce adding ratings, reviews and user content.

So a social marketplace has to be a good media product and a good marketplace at the same time.

## The media side: authors, content, distribution, audience

Four questions, each to be stated as a hypothesis and then tested:

- **Authors**: who produces the content and why they'd do it with you, for money, audience, fame, or just a place to keep what they already make.
- **Content**: text, pictures, video, stories. This one shapes the technical strategy too, because video costs far more to store than text, and AR or VR content would cost more again.
- **Distribution**: subscriptions, or a recommendation system that pushes content by interest. Recommendations need data you don't have during a cold start.
- **Audience**: why anyone should come, and what they get from it.

## Where do you find your first sellers?

Incentives come first: map the potential user's customer journey, find the moment your product fits into their life, and build a value proposition relative to the competition, which for a content product is anything that eats time, from a book to a walk with the kids. Then pick a segment that current players underserve. Calling a big YouTube creator to ask them to move to an unknown startup goes about as well as you'd expect. Someone not on any big platform, who grows with you, sticks with you emotionally and economically.

## Why does supply come before demand?

Supply sticks around longer, and a piece of content can be reused, recut and tested across distribution methods. Igor Sedachev said at Conf42 Cloud Native 2024: "If you somewhere create a demand but you have zero supply, you just burn your money and your efforts." If you insist on starting with demand, he wants you to have a good explanation for your team and a test first.

The flywheel is several growth loops stacked on top of each other: authors share their first video outside the platform and bring friends; then a second loop, such as challenges where viewers recreate a video with tools you make easy. The more loops you stack, the more network effects you get, and every free user still adds value through recommendations and search.

## Density, not averages

The last idea is the most transferable. A marketplace is a set of isolated submarkets, split by language and by theme. A new creator making chemistry videos in Japanese does nothing for the density of English chemistry videos, so you can't measure density on average. In a cold start, pick a few submarkets, test mechanics there, then scale what works to the neighbours. The product can stay universal; marketing and partnerships are where you focus by submarket.

## Who should watch

Product managers and founders building two-sided platforms, and engineers on marketplace teams who want the reasoning behind the roadmap. If you came to Conf42 Cloud Native for infrastructure, this one is a detour.

## Related Conf42 talks

- Dmitry Bardysh on [the future of traditional shopping](https://www.conf42.com/Cloud_Native_2024_Dmitry_Bardysh_ecommerce_future_shopping), at the same event.
- Daria Novosad on [product growth](https://www.conf42.com/Internet_of_Things_IoT_2024_Daria_Novosad_product_growth) at Conf42 IoT 2024.
- Jubin Thomas on [omni-channel optimisation in e-commerce](https://www.conf42.com/Machine_Learning_2024_Jubin_Thomas_ecommerce_omni_channel_optimization).

[Watch Igor Sedachev's talk](https://www.conf42.com/Cloud_Native_2024_Igor_Sedachev_supply_demand_marketplaces)

[Watch the talk on YouTube](https://youtu.be/nDqBI2sPbyI).

## Watch the talk

[Supply and demand in social marketplaces: how to solve cold-start problem?](https://www.conf42.com/Cloud_Native_2024_Igor_Sedachev_supply_demand_marketplaces) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
