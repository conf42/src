# A full disk and storage at 90% are the same page

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/devsecops2024/embeddings-group-alerts-not-keywords

In short: Birol Yildiz (ilert) at Conf42 DevSecOps 2024 on grouping duplicate alerts by meaning, using text embeddings and a tunable similarity threshold

Two alerts can share zero words and still be the same incident. At Conf42 DevSecOps 2024, Birol Yildiz, co-founder and CEO of ilert, shows how his team groups alerts by meaning rather than by text: turn each alert into a vector embedding, compare it with recent alerts, and fold anything close enough into one page. He then explains the pipeline well enough that you could build it yourself.

It is a vendor talk, demoed in ilert, but the second half is a recipe that works with any alerting stack.

## Why bother with alert grouping?

Alert floods drive up MTTA and MTTR and add stress at exactly the wrong moment, the major incident at 3am. Birol opens with a customer result: after two weeks of intelligent alert grouping, alert volume dropped by 93%, and response time improved by more than four hours.

He also tours the other places ilert uses AI across the incident lifecycle: a chat assistant that builds on-call schedules (a follow-the-sun rotation described in plain language), drafting status page updates from a few words, and post-mortems reconstructed from the war-room chat and monitoring data. On that last one, Birol said at Conf42 DevSecOps 2024, "it almost feels irresponsible not to use, not to leverage AI", with the model producing an 80% draft so the team spends its time on the learning part.

## Can a model tell a coffee machine from a water cooler?

The demo starts light. Using Postman to fire events into ilert, Birol sends an alert about the coffee machine on floor two, then the same problem reworded as the machine taking a coffee break, then a Java pun. All three land in one alert with a counter. Then the water cooler on floor two breaks: same floor, overlapping words, different thing, so it gets its own alert. That distinction matters, he points out, because the water cooler might belong to another team, and wrongly merging it means nobody gets paged.

The sharper test is technical. "The hard drive is full" followed by a storage alert about reaching a 90% limit share no words, and they still group. Then he replays 31 real Prometheus alerts from a production flood. With grouping off, that is 31 alerts. With grouping on, the blackbox HTTP probe failures collapse together while genuinely separate problems, a RabbitMQ node down, a hardware status warning, a firewall subnet running out of IPs, stay separate.

## How does the pipeline work?

Four steps, per his slides:

1. **Preprocess.** Normalise alerts into one format (ilert already does this across 100+ integrations), then clean them: drop unique IDs and timestamps, strip JSON and markdown down to plain text. That cuts tokens and stops the format from influencing the match.
2. **Vectorise.** Run the text through an embedding model. ilert self-hosts a general-purpose model from Hugging Face, trained on data that includes Stack Overflow, so it handles technical text. With millions of events a day, an external API call per alert was a performance and stability risk they didn't want. BERT, Sentence-BERT or OpenAI's embeddings are named as options.
3. **Deduplicate.** Store vectors in a vector database and, for each new alert, query for close neighbours within the grouping window (five minutes by default) using a similarity function such as cosine similarity. Above the threshold, it merges. An optional step has a generative model summarise the cluster.
4. **Feedback.** Thumbs up or down on each grouping, with the metrics exposed so you can tune.

## Is 0.75 the right threshold?

The default similarity threshold is 0.75 on a scale from 0 to 1: closer to 1 groups fewer alerts, lower groups almost everything. Birol is clear that the number has no meaning in isolation; 0.75 can suit one domain while another needs 0.9. ilert's answer is a preview slider that replays past alerts as you move it. He also flags model choice: a model trained mostly on English may behave differently if your alerts aren't in English.

## Who should watch

On-call engineers drowning in duplicate pages, and anyone building alert routing who wants a concrete, small-scale use of embeddings that isn't a chatbot. The demo is ilert; the design is portable.

## Related Conf42 talks

- Mandi Walls on [tackling alert fatigue](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue) at Conf42 SRE 2025.
- Leonid Yankulin on [making alerts actionable](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) at Conf42 Observability 2024.
- Ricardo Castro on [alerting with SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.

[Watch Birol Yildiz's talk](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise)

[Watch the talk on YouTube](https://youtu.be/YKuhDxdHuME).

## Watch the talk

[AIOps: New Approaches to Reduce Alert Noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
