# Personalisation wins the Spotify switch, but only if users trust the data deal

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/personalization-that-earns-trust

In short: Olanrewaju Oyedele (Codeweavers) at Conf42 Prompt Engineering 2024 on AI-powered personalisation, the models behind it and the privacy rules it has to follow

One good weekly playlist can move a customer for years. Olanrewaju Oyedele, Senior Digital Product Owner at Codeweavers, made that case at Conf42 Prompt Engineering 2024 with his own switch to Spotify, then walked through how AI personalisation moved from static segments to real-time profiles, the models that power it, and why consent and audits decide whether users stay or leave.

Set expectations: this is a product-level overview of the field, not a case study of a system he built. The abstract talks about his own work; the talk itself stays general, with Amazon, Spotify and Netflix as the examples. It's a good primer for product owners and a quick refresher for engineers.

## Why does personalisation matter?

He defines AI personalisation as machine learning and predictive analytics that use browsing history, purchases and cross-device interactions to predict what a user wants next, and then serve individual content, product suggestions or even dynamic interfaces.

The numbers he cites are big ones: McKinsey's 2023 report, he says, links tailored experiences to a 50% rise in user interaction and up to a 200% rise in conversion rates, and users are 60% more likely to return when interactions feel personalised. The anecdote is more convincing than the statistics. Olanrewaju Oyedele said at Conf42 Prompt Engineering 2024: "I switched to Spotify from another music app due to how highly relatable the mix I get on Spotify is." He's been there for more than three years.

## What changed from segments to real time?

Older personalisation was static: broad groups by demographics (everyone aged 20 to 30 with similar interests) or purchase history (you bought this, so here is something like it). It works up to a point and ignores the individual. AI makes it adaptive. Dynamic user profiles update continuously with current behaviour and context, such as the time of day someone is active, so recommendations shift as tastes do. If a user suddenly starts on a new music genre, Netflix- and Spotify-scale engines adjust quickly, and that responsiveness is what keeps retention up.

## Which models do the work?

Two families carry most of it:

- **Collaborative filtering:** if two users engaged with similar content, recommend to one what the other liked. It uses individual and collective behaviour, so it works even when a user's own activity on an item is thin. Spotify's Discover Weekly is his headline example.
- **Neural networks:** they combine clicks, dwell time and purchase patterns into a detailed preference profile and predict what will engage.

The data comes from web interactions, app usage and purchase history, processed in real time. For teams that would rather buy than build, he names Adobe Experience Cloud, Google AI and Salesforce Einstein. On the payoff, he cites the figure that Amazon's recommendations account for 35% of its sales.

## What can go wrong?

Three things. Privacy, under regimes such as GDPR in Europe and CCPA in California, where getting it wrong means penalties and lost trust. Bias: a model trained on skewed data can favour some groups and narrow the diversity of recommendations. And infrastructure, which is complex and resource-hungry at scale.

His fixes are practical: publish clear data usage policies, make personalisation opt-in, and audit algorithms for bias regularly. On the UX side, don't bombard users with suggestions; a subtle, contextual recommendation feels curated rather than pushy.

## How do you start?

His four-step plan: map the user data you have (web, app, purchases), set specific goals such as engagement or retention, train on diverse datasets to limit bias, and keep refining based on metrics and feedback, because personalisation is never a one-off project. Looking ahead, he expects AR and VR try-ons (clothes, furniture in your living room) and predictive personalisation that suggests the trip or the meal before the user asks.

## Who should watch

Product owners and managers building a personalisation roadmap, and engineers who want the business framing before they pick a recommender architecture. If you want implementation detail, pair it with the more technical talks below.

## Related Conf42 talks

- Vedant Agarwal on [real-time personalisation with neural ranking systems](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) at Conf42 Chaos Engineering 2025.
- Sergey Polyashov on [ML-powered search and recommendation](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) at Conf42 Machine Learning 2025.
- Sai Kumar Bitra on [observability for real-time personalisation engines](https://www.conf42.com/Observability_2025_Sai_Kumar_Bitra_scaling_engines_personalization) at Conf42 Observability 2025.

[Watch Olanrewaju Oyedele's talk](https://www.conf42.com/Prompt_Engineering_2024_Olanrewaju_Oyedele_personalization_ai_userexperience)

[Watch the talk on YouTube](https://youtu.be/IVEeLrklGL0).

## Watch the talk

[AI-Powered Personalization: Crafting Hyper-Relevant User Experiences](https://www.conf42.com/Prompt_Engineering_2024_Olanrewaju_Oyedele_personalization_ai_userexperience) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
