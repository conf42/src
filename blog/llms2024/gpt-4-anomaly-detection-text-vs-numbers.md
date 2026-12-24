# GPT-4 spots nonsense in movie reviews, not in your energy data

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/gpt-4-anomaly-detection-text-vs-numbers

In short: Chloe Caron (Theodo) at Conf42 LLMs 2024 on testing GPT-4 as a data anomaly detector, prompt tricks that doubled its hit rate, and BigQuery ML for numbers.

Can you paste a CSV into GPT-4 and ask it what looks wrong? At Conf42 LLMs 2024, Chloe Caron, Architect Developer at Theodo, ran that experiment properly, and the answer depends on the data: close to 100% of planted anomalies found in text, 68% at best in numbers, and a better tool for the numbers already sitting in BigQuery.

## Why bother with an LLM?

The motivation is bad data quality, which she ties to an average 12% revenue loss for US companies. Bad data leads to wrong decisions, erodes trust between the data team and the business and with users, and creates security risks for sensitive data. Data observability tools such as Sifflet and Elementary exist, and for well-structured data classic methods like autoencoders work. The case for OpenAI is flexibility across structured, semi-structured and unstructured formats. And, she admits, developer curiosity.

She separates two kinds of anomaly up front. A cloudy day that drops solar generation to near zero is an anomaly, but a real one. The talk targets the other kind: errors caused by bad data.

## The baseline: 32%

A toy test with a duplicated ID and a negative cost works fine. The real test uses UK electricity demand and generation data from Kaggle, with anomalies planted by hand: a minus one in a column that is always positive, a 10 where the value should be around 9000. On that, most runs found nothing. GPT-4 beat GPT-3.5, more anomalies made each one harder to find, and adding more lines of data did not help much. With two anomalies in 20 lines, GPT-4 found 32% of them on average.

## Prompt engineering takes it to 68%

Three techniques moved the number, each measured against the baseline rather than added together:

- **Chain of thought** (a simple *let's think step by step* plus a list of steps): +8%.
- **Few-shot**: two example exchanges, one with bad data and its expected answer and one with clean data. +24%.
- **Self-reflection and multi-step**: get an answer, ask the model to check it with *are you sure? take your time*, then a separate step to convert the result to JSON for the rest of the pipeline. +28%.

Combined, GPT-4 reached about 68%. Her verdict: a real improvement, but not something you can trust without checking. GPT-3.5 stayed at 16% on the numeric data whatever the prompt.

## Text is a different story

Swap the energy table for movie reviews with planted ads and nonsense sentences, and GPT-3.5 jumps to 78% while GPT-4 reaches nearly 100%. The explanation is in the name. "It hasn't been trained to understand mathematical concepts," Chloe Caron said at Conf42 LLMs 2024; it can struggle with which of two numbers is bigger. The catch is that most of the data in finance, healthcare and many other industries is numerical.

## BigQuery ML for the numbers

For numerical data she turns to BigQuery's built-in anomaly detection. Pick a model that fits the data (ARIMA_PLUS, since this is a time series), train one per column, then run `ML.DETECT_ANOMALIES` with a probability threshold. Columns were treated as independent for the experiment.

First run: all five planted anomalies found, along with 21 false positives in 28 lines. Some of those were natural anomalies like the cloudy-day dips. Three fixes, with mixed results:

- **Raise the threshold** from 95% to 99%: all five still caught, fewer false positives.
- **Add more training data** (a whole year of 2016 to judge two days of 2017): worse, because the model overfit.
- **Tune the non-seasonal order terms**: p (autoregressive order, 0 to 5), d (differencing, 0 to 2) and q (moving average order). Lower p and d, leaning towards a moving average model, cut false positives.

With tuning and the higher threshold, she was down to one false positive in 28 lines.

Cost matters too: OpenAI is not cheap for this. In her comparison, two Mistral models trailed GPT-3.5 and GPT-4, but not by much.

## Who should watch

Data engineers tempted to drop an LLM into a data-quality pipeline. The numbers give you a realistic expectation, and the BigQuery section is a short guide to tuning ARIMA_PLUS for anomaly detection.

## Related Conf42 talks

- Santosh Kumar Sana on [AI-powered anomaly detection in cloud data pipelines](https://www.conf42.com/Machine_Learning_2025_Santosh_Kumar_Sana_pipelines_quality_anomaly).
- Anais Dotis-Georgiou on [Quix, Hugging Face and InfluxDB for anomaly detection](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face).
- Priyank Jain on [a KPI-agnostic anomaly detection pipeline for retail](https://www.conf42.com/MLOps_2026_Priyank_Jain_anomaly_detection_retail).

[Watch Chloe Caron's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies)

[Watch the talk on YouTube](https://youtu.be/2EQ28kMx_ZA).

## Watch the talk

[How well do LLMs detect anomalies in your data?](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chloe_Caron_llms_detect_anomalies) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
