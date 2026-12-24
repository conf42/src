# Users don't report bugs, they leave, and analytics shows where

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/frontend-analytics-amplitude-experiments

In short: Raju Dandigam of Navan at Conf42 Machine Learning 2025 on front-end analytics with Amplitude, from event planning to funnels, A/B tests and debugging.

Most users never report a bug or a confusing form. They just leave. At Conf42 Machine Learning 2025, Raju Dandigam, a staff engineer at Navan, explains how front-end analytics catches those silent failures, using Amplitude as the worked example: plan your events, build funnels, run A/B tests and debug a conversion drop from real user behaviour.

It's a practical introduction aimed at the whole product team, not just data folks, and it's refreshingly honest that tracking everything is a mistake.

## Seeing the app through the user's eyes

Dandigam's definition is a good one: front-end analytics is like putting on glasses that show the app through the user's eyes. Where they click, how far they scroll, how long they stay, and where they rage-click out of frustration. The value is fast, reliable feedback; launch a new pricing page and you can see whether it helps or hurts signups without waiting for a gut feeling or a complaint.

Everyone benefits differently. Product teams prioritise features that matter. Engineers debug based on real usage instead of guessing. Growth teams run experiments and optimise flows. Designers validate layouts against behaviour. The shared data gives all of them the same picture.

## Four kinds of analytics

He sorts the field into four types. Behavioural: what users did, clicked, dropped or stayed. Technical: load time, JavaScript errors and anything that stops a user proceeding. Experimental: A/B testing which variant performs better. Session replay: watching what the user saw, which is great for debugging and UX reviews. The aim is to capture intent (searching for a product, starting a signup, hovering on a help icon), not just clicks.

He names Amplitude, Mixpanel, PostHog and Sentry among the popular tools, and picks Amplitude for the talk because it is easy to set up and self-serve: a product manager can build a funnel or cohort and share a dashboard without writing SQL.

## Plan the events before you log them

The integration itself is short. Import the library for your framework, initialise it with the API key, and call a log function with an event name and properties when the user acts; his example is React. The more important advice is about what to log. Don't track everything: it bloats the data, and most tools charge by volume. Start with a clean event list and the properties you think you'll need, use consistent names, and group related actions. Pass the user ID at login so a person's actions connect across sessions, letting you see anonymous and logged-in behaviour together.

## Funnels, experiments and time-travel debugging

The signup funnel is the central example: signup start, email entered, signup success. If 70% start and only 20% finish, there's friction. Test a shorter form, an accordion or a single page, roll variants to segments, and compare. Amplitude Experiment splits users into A (old design) and B (new call to action) and reports conversion per cohort, so you can say which version wins with numbers instead of opinions.

For engineers, the debugging use case is the hook. A feature ships and conversion drops. Filter by browser or version, correlate with the deployment, then use session replay to watch where users got stuck. Dandigam calls it time travel for debugging, which is about right. His conclusion: analytics isn't about dashboards, it's about closing the feedback loop between what you build and what users experience.

## Who should watch

Front-end engineers, PMs and tech leads setting up product analytics for the first time, or cleaning up a tracking plan that grew without one. Experienced experimentation teams will know the material.

## Related Conf42 talks

- Riteek Srivastava on [running an A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale).
- Pratham Yadav on [managing analytics logic safely when a feature flag changes a KPI](https://www.conf42.com/Feature_Flags_2026_Pratham_Yadav_flag_kpi_analytics).
- Bhavana Reddy Chadagonda on [scalable experimentation and A/B testing in the cloud-native era](https://www.conf42.com/Kube_Native_2025_Bhavana_Reddy_Chadagonda_abtesting_experimentation_careers).

[Watch Raju Dandigam's talk](https://www.conf42.com/Machine_Learning_2025_Raju_Dandigam_action_smarter_products)

[Watch the talk on YouTube](https://youtu.be/QGb2ropKcXo).

## Watch the talk

[Turning Data into Action: Front-End Analytics for Smarter Products and Engineering Growth](https://www.conf42.com/Machine_Learning_2025_Raju_Dandigam_action_smarter_products) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
