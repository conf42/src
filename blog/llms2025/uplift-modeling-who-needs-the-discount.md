# Uplift modeling finds who actually needs the discount

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/uplift-modeling-who-needs-the-discount

In short: Dmitriy Zolotukhin, Chief Data Officer at START, at Conf42 LLMs 2025 on uplift models for subscription offers and the data splits that made them stable.

A discount sent to someone who would have subscribed anyway is just money handed back. At Conf42 Large Language Models 2025, Dmitriy Zolotukhin, Chief Data Officer at START, explained how his team used uplift modeling to decide which users of a video streaming service should get a subscription offer, and then spent most of the talk on the less glamorous part: getting the model to give the same answer twice.

This is a classic ML talk, not an LLM one. No language models appear; what you get is a clear case study of causal targeting and an honest account of validation pain.

## The business problem: buy the subscriber, not the coupon

The service makes money two ways: monthly subscriptions, or ads for users who don't subscribe. A discount is worth it if it converts someone who would otherwise stay on the ad tier, because recurring payment beats ad revenue. It is wasted on someone who was going to pay full price. Uplift modeling predicts exactly that difference: how a user's likelihood to subscribe changes if they are targeted versus not.

Requirements beyond accuracy were stability and adaptability. User acquisition is expensive, so experiment data is precious, and demand for films and shows swings with every new release. The model must not overfit to whatever is popular this month.

## The experiment and the features

The training data came from an experiment: the test group was offered a free six-day trial extension, shown so it couldn't be missed, while the control group got nothing. After the bonus period they recorded who converted to paid. Features came from how each user interacted with the smart TV app, the player, search (including how many searches returned nothing) and project pages, selected by their Gini score against conversion.

The evaluation metric is a Gini-style uplift curve: rank users by predicted uplift, compute the conversion difference between test and control as you move down the list, and compare the area against random ranking.

## Random splits gave random results

Here is the part that makes the talk worth watching. With ordinary random train and test splits, model quality swung between extremes depending on the split, sometimes no better than random ranking. Fixing the validation set and bootstrapping the training set didn't calm it down even after hundreds of runs.

So they tried, in order: splitting by registration date (older users train, newest users test, which mirrors production where the model scores new arrivals); stratified sampling on active days, conversion and whether the offer was shown, adding 1,000-sample chunks only if train and test scores stayed within 5% of each other; and Thompson Sampling over clusters of the remaining data, with a Beta distribution per cluster updated on whether each training attempt succeeded. Each step reduced the scattered peaks in the score distribution, but none alone produced a clean cluster of high-uplift users at the top.

## The combination that converged

The final method combined both ideas: the oldest 50% of users as the initial training set, then Thompson Sampling to pull more data from the newer half cluster by cluster. Zolotukhin says this almost always converged and ranked users tightly enough at the top to pick a threshold. They chose the top 20% by predicted uplift for the offer, with small randomised no-discount and all-discount groups kept as a gold-standard control. Next on the list: testing discount sizes and lengths, and the timing of the offer after the trial.

## Who should watch

Data scientists working on retention, pricing or marketing offers, and anyone who has seen a model's validation score wobble with the random seed. The talk is short and the transcript is rough, but the sequence of fixes is a good playbook.

## Related Conf42 talks

- [Building Intelligent Retention Engines: Real-Time Churn Detection with AI on Kubernetes](https://www.conf42.com/Kube_Native_2025_Gaurav_Sunkar_retention_churn_ai) by Gaurav Sunkar at Conf42 Kube Native 2025.
- [Data Science Careers via A/B Testing: Scalable Experimentation in Cloud-Native Era](https://www.conf42.com/Kube_Native_2025_Bhavana_Reddy_Chadagonda_abtesting_experimentation_careers) by Bhavana Reddy Chadagonda at Conf42 Kube Native 2025.
- [Leveraging AI-Driven Insights for Incident Management: Enhancing Customer Retention through Strategic Personalization](https://www.conf42.com/Incident_Management_2024_Anandakumar_Kumaravelu_4_ai_retention_personalization) by Anandakumar Kumaravelu at Conf42 Incident Management 2024.

[Watch Dmitriy Zolotukhin's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Dmitriy_Zolotukhin_subscription_uplift_modeling).

[Watch the talk on YouTube](https://youtu.be/jrmknl4rGf4).

## Watch the talk

[Optimizing Subscription Services with Uplift Modeling](https://www.conf42.com/Large_Language_Models_LLMs_2025_Dmitriy_Zolotukhin_subscription_uplift_modeling) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
