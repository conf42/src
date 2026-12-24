# Uplift models and stream forecasts for spending music marketing money

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/uplift-modeling-stream-forecasting-music

In short: Maksim Kariagin of Metyis at Conf42 Cloud Native 2025 on uplift modelling and stream forecasting for music marketing, served by Streamlit and FastAPI.

The interesting question in music marketing isn't who will stream a track, it's who will stream it because you paid for the ad. At Conf42 Cloud Native 2025, [Maksim Kariagin](https://www.conf42.com/Cloud_Native_2025_Maksim_Kariagin_technology_media_analysis), Data Science Lead at Metyis, who previously led research and analysis at Warner Music Group, showed two applications that answer money questions for a label: uplift modelling for ad targeting and stream forecasting for budget planning.

It's a short, well-structured talk of about thirteen minutes. The two case studies are concrete, and the closing architecture is deliberately simple.

## The music business drowns in data

Kariagin maps the industry onto five pillars: A&R (finding talent), recording and production, promotion and marketing, release and distribution, and monetisation and royalties. Each throws off data. At Warner Music Group he cites over 2.5 trillion streaming data points, 15,000 tracked parameters, data shared by 180 companies and 10 billion transactions a day. His diagnosis is that labels and artists know AI could help but don't know where to apply it; having the data isn't the problem, making sense of it is.

The sources he names: streaming platforms like Spotify, Apple Music, Amazon and YouTube for plays, skips and playlist adds; Chartmetric for fan engagement across platforms; and Librosa, the Python library, for audio features like tempo, pitch and mood.

## Why uplift, not just propensity

Each streaming service keeps its own data, so a label can't follow a listener across platforms. That limits classic customer modelling, and it's why he focuses on uplift modelling and forecasting.

The uplift setup is the textbook two-model approach: one model predicts engagement for users who saw an ad, another for users who didn't, and the uplift is the difference. You spend on the people whose behaviour the ad changes, not on fans who would have listened anyway. Applied to campaigns on TikTok and Spotify, he reports a 30% reduction in the cost of getting a track added to a user's library compared with traditional segmentation.

## Forecasting streams, then reading the model

The second case is a three-month stream forecast built from historical streaming trends, track metadata and the data sources above, using around 700 features. He reports forecasting accuracy improving by 60%, which matters for a group of independent labels such as Atlantic allocating budgets.

The better idea is what happened after the forecast. To interpret the model they built partial dependence plots, which showed a plateau: past a point, more marketing budget doesn't buy more streams. Reallocating spend based on where the curve flattens saved 27% of marketing costs without losing performance, he says. Every marketing team suspects its spend has diminishing returns; a plot that shows where they start is far easier to defend in a budget meeting.

## The cloud native part is pleasantly small

The serving architecture is a Streamlit front end where business users enter a scenario, a FastAPI backend that receives the request, runs the model and returns the forecast, and the result shown back in Streamlit in real time. No platform sprawl, just the minimum to put a model in front of the people who decide the budget.

His closing line of thought: AI is there to amplify creativity, not replace it, and the goal is connecting music with the right audience.

## Who should watch

Data scientists in media, marketing or any business with ad spend, and engineers who want a compact example of model-to-business-user delivery. If you need causal inference rigour (how the control groups were built, how uplift was validated), the talk stays at overview level.

## Related Conf42 talks

- [Optimizing Subscription Services with Uplift Modeling](https://www.conf42.com/Large_Language_Models_LLMs_2025_Dmitriy_Zolotukhin_subscription_uplift_modeling) by Dmitriy Zolotukhin at Conf42 Large Language Models 2025.
- [Forecasting time-series with Polars and Deno](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) by Piotr Stepinski at Conf42 Machine Learning 2024.
- [Harmonizing Code and Melody: Making Electronic Music Creatively](https://www.conf42.com/Python_2025_Jan_Van_Wassenhove_code_music_electronic) by Jan Van Wassenhove at Conf42 Python 2025, for the creative side.

[Watch Maksim Kariagin's talk](https://www.conf42.com/Cloud_Native_2025_Maksim_Kariagin_technology_media_analysis) or the [YouTube recording](https://youtu.be/y5FkZlwIkig).

## Watch the talk

[Cloud-Native AI in Entertainment: Revolutionizing the Music Industry with Data Science](https://www.conf42.com/Cloud_Native_2025_Maksim_Kariagin_technology_media_analysis) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
