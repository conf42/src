# Vibe marketing is vibe coding for campaigns, data leaks included

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/vibe-marketing-is-more-than-vibes

In short: Udipta Basumatari (Thravos.io) at Conf42 Machine Learning 2025 demos vibe marketing with LLMs, and the data safety framework it still needs.

If vibe coding is prompting your way to a working app, vibe marketing is prompting your way to a working campaign. At Conf42 Machine Learning 2025, [Udipta Basumatari](https://www.conf42.com/Machine_Learning_2025_Udipta_Basumatari_vibe_marketing_genai), Chief Marketing Officer at Thravos.io, explains what the term actually means, demos it with ChatGPT and Canva, and then spends a welcome chunk of the talk on where it goes wrong.

Udipta has 16 years in marketing, MarTech and go-to-market, including running Adobe Media Optimizer from 2014 to 2019, so he has watched marketing move from predictive machine learning to generative models first-hand.

## The vibe is the smallest part

He opens by admitting he doesn't love the name, because it suggests the job is matching your audience's mood. That's maybe 20% of it, he says. The term borrows from Andrej Karpathy's "vibe coding", and Udipta proves the point with a travel-map website he vibe coded in about eight hours after 15 years away from programming.

Applied to marketing, the idea is that anyone, not only marketers, can work with LLMs to shrink the loop from campaign planning to execution, iteration, reporting and re-optimization. That means personalization down to the individual, rapid content creation and testing, and feeding customer reviews and comments straight into a model to decide the next move.

## Real campaigns, real numbers

The examples are the fun part. Coca-Cola let fans generate art with DALL-E inspired by its branding and got over 120,000 submissions and over 7 million social impressions. Heinz used image generation for ketchup bottle visuals and saw a 40% higher ROI on AI-generated video ads. Mango used virtual models for a summer collection. Virgin Voyages sent personalized video invitations from a deepfake Jennifer Lopez, which is either delightful or unsettling depending on your relationship with your inbox.

## The demo: fast, then human

The live demo pretends Udipta runs a campaign for Hoka. His best practice: open a separate ChatGPT thread per channel (X, in this case), seed it with instructions, then paste a refined brief with audience, brand guidelines, key phrases and colour palette. He asks for three ad copy variations and three images, and gets copy he'd happily ship.

Then the honesty. One generated image has text that doesn't contrast with the background, so a human has to catch it. The work is maybe five or six times faster, not hands-off. He also runs out of image credits mid-demo, which is the most relatable moment of the conference. Canva covers the manual fallback with AI background removal and templates.

Two smaller demos land harder. A sentiment analysis of customer reviews, built with free Python libraries and ChatGPT-written code, took about 20 minutes and revealed that login issues were the top complaint. A segmentation for a gaming company suggested nudging players towards "whale" spending levels.

## The ecosystem is fragmented

The first problem: tools that push ads to Facebook and Google over APIs don't generate the copy, and tools that generate copy don't push. You can't automate end to end yet, so someone experienced still glues it together.

## Data safety is the serious one

The second problem is bigger. Udipta recalls the Samsung developer who pasted product source code into ChatGPT. His answer is a data security framework from his time at Salesforce:

- **Secure data retrieval**, so only sanctioned data reaches the model.
- **Grounding**, where personalization happens, with masking and encryption. His example: Ticketmaster should send pop concert offers to him and jazz offers to his wife, without leaking either profile.
- **A gateway** with contractual or technical zero retention at the LLM provider, or locally hosted models if you can afford them.
- **Generation guardrails** against hallucination and toxicity.
- **An audit trail** to know what happened, when, and who was at the wheel.

His warning to smaller companies is that skipping this now will haunt them later.

## Who should watch

Marketers and growth engineers experimenting with LLMs, and the platform or security engineers who will be asked to make it safe. It's a broad, practical tour rather than a deep technical build.

## Related Conf42 talks

- [Venkata Sai Chaitanya Gatreddi on LLMs in marketing strategy](https://www.conf42.com/Large_Language_Models_LLMs_2024_Venkata_Sai_Chaitanya_Gatreddi_revolutionizing_marketing_strategies) covers the same shift a year earlier.
- [Murthy Chandrapaty and Chakravarthy Kalva on AI-driven decisioning in B2C marketing](https://www.conf42.com/Machine_Learning_2026_Murthy_Chandrapaty_Chakravarthy_Kalva_decisioning_b2c_marketing) goes beyond send-time optimization.
- [Rao Marapatla on nonprofit marketing analytics](https://www.conf42.com/Chaos_Engineering_2025_Rao_Marapatla_analytics_marketing_insights) tackles the fragmented-tools problem with a unified API layer.

[Watch Udipta Basumatari's talk](https://www.conf42.com/Machine_Learning_2025_Udipta_Basumatari_vibe_marketing_genai) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/TnICIQ208wg).

## Watch the talk

[ML & GenAI for Vibe Marketing: Designing the Future of Audience Connection](https://www.conf42.com/Machine_Learning_2025_Udipta_Basumatari_vibe_marketing_genai) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
