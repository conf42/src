# Your click-through rate is measuring position, not relevance

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/your-ctr-is-measuring-position-not-relevance

In short: Aditya Singh of UW-Madison at Conf42 Python 2025 on correcting position bias, attention decay and format effects in search and recommendation metrics.

The item in slot one gets the most clicks, and your ranking model learns that it must be the best item, which keeps it in slot one. At Conf42 Python 2025, Aditya Singh of UW-Madison presents a framework for evaluating search and recommendation systems that separates how good content is from where it happened to be shown.

Traditional engagement metrics like click-through rate and conversion miss three things, in Singh's framing: position bias, the messy ways people actually interact (scrolling past, hovering, partial views, coming back), and the way different content formats influence each other. Ignore them and the feedback loop does the rest.

## Discount the click by the slot it came from

The first model is a position bias model: the probability of a click at position i includes an attention discount factor for that position. Normalise raw CTR by it and the apparent star in the top slot often looks much closer to baseline. Singh gives one calibration from their data: position five needed roughly a 3x adjustment to reflect true engagement. The second model is temporal decay of attention, which he says isn't linear: users have bursts of renewed interest when they hit something highly relevant. The third is cross-item influence, how one item changes engagement with its neighbours.

## Layout beats rank more often than you'd think

The observations are the fun part. On a mobile screen that shows three items on load, the fourth position behaves differently from the first three, and the pattern repeats around position eight. In a tile layout, the item ranked fifth can outperform the one ranked fourth simply because it sits right below the top result while number four is pushed to the far right. He sees a left-side bias in horizontal layouts (likely tied to reading direction), sharp drops at folds he calls attention cliffs, and a threshold where users switch from systematic to exploratory browsing, like nobody going to page three of search results unless they are hunting for something specific.

## You can't correct what you don't log

All of this depends on a data collection layer most teams don't have, and Singh is blunt that you should build it. Viewport tracking for real visibility. Scroll depth, computed as the viewport bottom over page height. Visibility time, summed per item. An attention score, active time over total time. Session journeys and content format metadata on top. The relative attention score he plots combines viewport time, active engagements and scroll velocity near the item, and the gap between the theoretical curve and observed behaviour is exactly what the framework sets out to measure.

## Formats change each other's numbers

The cross-format matrix is the most surprising slide. Singh notes the numbers are adapted rather than exact because some can't be shared, but the patterns hold: short-form video creates what he calls an attention halo that lifts engagement with neighbouring content for a few positions, interactive elements build engagement momentum, and complementary pairs such as an infographic followed by detailed text boost each other. If you evaluate each item alone, you credit the text for the video's work.

## What changed, and what's next

Reported results include better prediction reliability, higher optimisation success, and one team shortening its A/B testing cycles. Next directions: personalised normalisation per user, metrics for immersive formats, models that adapt online as behaviour drifts, and privacy-first, federated analytics.

## Who should watch

Ranking and recommendation engineers, data scientists who own engagement dashboards, and anyone whose A/B tests keep crowning whatever was placed at the top. It is framework-level and math-light; the slides hold the formulas.

## Related Conf42 talks

- [Sergey Polyashov's ML-Powered Search and Recommendation 101](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) (Conf42 Machine Learning 2025), a good foundation before this one
- [Vedant Agarwal on real-time personalization with neural ranking systems](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) (Conf42 Chaos Engineering 2025)

[Watch Aditya Singh's talk](https://www.conf42.com/Python_2025_Aditya_Singh_precision_metrics_framework)

[Watch the talk on YouTube](https://youtu.be/z9b1F5h6V8M).

## Watch the talk

[Precision Metrics Framework: Context-Aware Evaluation for Search and Recommendation Systems](https://www.conf42.com/Python_2025_Aditya_Singh_precision_metrics_framework) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
