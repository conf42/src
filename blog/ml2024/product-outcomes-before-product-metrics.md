# Business outcomes lag, so discover with product outcomes

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/product-outcomes-before-product-metrics

In short: Quoc Cuong Nguyen (Spotify) at Conf42 Machine Learning 2024 on data-driven product discovery that starts from product outcomes, not a pile of metrics

Large products collect millions of data attributes and billions of data points a day, which makes picking the ones that matter for discovery the hard part. At Conf42 Machine Learning 2024, Quoc Cuong Nguyen, Product Manager at Spotify, explains how to cut through it: start from a desired outcome, translate business outcomes into product outcomes, pick metrics by product life cycle stage, and add qualitative data for the why.

His starting definition: "product discovery is essentially a decision making process," Quoc Cuong Nguyen said at Conf42 Machine Learning 2024, which means it needs data as input. The trick is knowing which data.

## Business outcomes vs product outcomes

He defines discovery as identifying key problems and their best solutions to achieve a desired outcome, and leans on Teresa Torres, author of Continuous Discovery Habits: good discovery starts with a clear desired outcome.

The catch is that teams are usually handed business outcomes: grow users, revenue, profit, retention. Those are lagging indicators; by the time you can measure them, it's too late to act. So the team's job is to turn them into product outcomes. If the business outcome is revenue growth, product outcomes might be existing customers buying more, paying more for the same product, or new customers from new countries or segments starting to buy. Product outcomes are leading indicators, give fast feedback loops, and are largely within the team's control.

## Pick metrics by life cycle stage

Then translate product outcomes into metrics, chosen by where the product is:

- **Early stage**: retention, because users must see value before anything else matters. Track churn, DAU/WAU ratio and engagement.
- **After product-market fit**: scaling. Sign-ups, conversion and customer acquisition cost show whether acquisition works and whether new users become engaged ones.
- **Established**: revenue and profitability. Average revenue per user, customer lifetime value and free-to-paid conversion.

Quantitative data tells you what users do; it doesn't tell you why. User interviews, usability tests and customer support conversations supply the motivations, frustrations and emotions that complete the picture.

## Netflix and Spotify as proof

Netflix personalises recommendations, layouts and thumbnails per user to improve engagement and retention, an effort estimated to have created a $1 billion revenue uplift. It also uses viewing data to spot gaps in its catalogue and decide what to produce or acquire, which is how House of Cards, Stranger Things and Orange Is the New Black came about.

Spotify's Discover Weekly drops a new personalised playlist every Monday. The data also shapes strategy: noticing that users built playlists by hand for activities like working out, Spotify started generating them automatically. And it shares insights back through Spotify for Artists, helping artists with targeted marketing and tour planning.

## The two classic mistakes

The first is focusing on the wrong metrics, ones that don't align with the desired outcome. The second is relying on data so heavily that "data becomes a blocker instead of a leverage," as he put it, which bites early-stage products hardest, because data is scarce there. Product teams have to be comfortable deciding with imperfect information. Watch data quality too: inaccurate data leads to misleading measurements and worse decisions.

## What it takes to do this well

His five factors: clear goals and success metrics from a sharp product vision; the right tool set (BI platforms, user research tools, an A/B testing framework); a data-driven culture across the organisation, not just the product team; experimentation, so you can quantify impact and validate assumptions; and data hygiene, with robust collection and validation behind every insight.

## Who should watch

Product managers who feel buried in dashboards, and engineers who want to understand why their PM keeps asking about leading indicators. It's a compact framework talk with no Spotify internals beyond the public examples.

## Related Conf42 talks

- Jesse Anderson on [why most data projects fail](https://www.conf42.com/Machine_Learning_2024_Jesse_Anderson_data_projects_failure) at the same event.
- Riteek Srivastava on [an A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale) at Conf42 Chaos Engineering 2023.
- Adhikar Babu on [AI in fintech from a product manager's view](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification) at Conf42 Machine Learning 2024.

[Watch Quoc Cuong Nguyen's talk](https://www.conf42.com/Machine_Learning_2024_Quoc_Cuong_Nguyen_datadriven_product_discovery)

[Watch the talk on YouTube](https://youtu.be/oonsb29WAUg).

## Watch the talk

[A data-driven approach to Product Discovery](https://www.conf42.com/Machine_Learning_2024_Quoc_Cuong_Nguyen_datadriven_product_discovery) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
