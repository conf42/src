# Catching fake-review rings in real time with Kafka, Flink and GNNs

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/catching-fake-review-rings-in-real-time

In short: Satyanandam Kotha explains at Conf42 Machine Learning 2025 a hybrid streaming and graph architecture that flags coordinated fake reviews in milliseconds.

A five-star toaster review claiming the appliance changed someone's life is either a very good toaster or a fraud ring at work. Satyanandam Kotha opened his Conf42 Machine Learning 2025 talk with that joke, then showed the system behind it: a real-time fraud detection pipeline on Apache Kafka and Apache Flink that combines four detection methods, including graph neural networks, to catch coordinated fake reviews as they are posted.

Kotha presents it as a system running in production across 12 e-commerce platforms, and the talk is a tour of how it is built.

## Speed matters because fraud is coordinated

The threat model is the useful starting point. Fake reviews are rarely random; they come from campaigns run through many well-prepared fake accounts that post in a way designed to look natural. Every hour a fake review stays up, it shifts buying decisions, buries honest sellers and costs the platform credibility. So detection has to happen while the review is arriving, not in a weekly batch job.

## Kafka in, Flink through, graphs on the side

The architecture has four parts. Kafka carries the stream of reviews with fault tolerance. Flink processes it with very low latency and, importantly, keeps state: with RocksDB as the state backend, the system remembers user behaviour over long periods, which is how it catches an account that behaves for months and then turns. Detection models are deployed horizontally so throughput grows by adding servers. And a custom graph database maps relationships between accounts, reviews and products to expose clusters.

Kotha also describes custom sparse graph representations that skip unnecessary edges, which he says cut memory by 40% and made graph queries three times faster.

## Four detectors that cover each other's blind spots

The detection layer is hybrid on purpose, because fraud does not look the same twice:

- **Ensemble models** where each member watches a different signal, such as posting time, review content or account history.
- **Graph neural networks** that look at who is connected to whom, so ten accounts reviewing the same products at the same times with similar ratings stand out as a group.
- **Behavioural analytics** for odd posting rates, unusual hours or an account that only ever reviews one seller's products.
- **NLP** for templated phrasing, overly positive language and machine-generated text, which matters more now that fraudsters use AI tools too.

He is candid about why one method is not enough: NLP alone misses natural-sounding fakes, behavioural models miss quiet accounts, and graph models need data before they kick in. Combined, they lift precision and recall together, which is the hard part. A strict system flags real reviews and annoys users; a loose one lets fraud through.

## Eight accounts are enough to spot a campaign

The coordinated-campaign section is the sharpest idea. Rather than waiting until hundreds of accounts are obviously involved, the system uses thresholds and temporal pattern analysis to flag groups as small as eight accounts, for instance eight accounts reviewing the same product in a short window with no prior interaction with it.

## Privacy is designed in, not added

Kotha covers three privacy techniques: federated learning so raw data stays where it was collected, differential privacy noise on aggregated results, and homomorphic encryption so inference can run on encrypted data. On operations, he reports around 10 ms detection latency, handling five times normal traffic at peaks like Black Friday, near-linear scaling with about 5% overhead, daily retraining that adapts to new patterns within 24 hours, and microservices with CI/CD, A/B tests and canary rollouts so a new detector ships without touching the rest. The production results he cites are a 78% drop in fake reviews and uptime above 99%.

## Who should watch

Trust and safety engineers, anyone building streaming ML with Flink, and teams who need fraud signals that survive adversaries adapting. The talk is architecture-level; you will not see model code, but you will get a clear map of which component does which job.

## Related Conf42 talks

- Sandeep Jarugula on [AI-powered fraud detection with behavioural analytics in cloud-native financial systems](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security).
- Ankit Virmani on [designing streaming data pipelines](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines).

[Watch Satyanandam Kotha's talk](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection)

[Watch the talk on YouTube](https://youtu.be/h8g3InMPpZ8).

## Watch the talk

[Real-Time Fraud Detection at Scale: An Advanced Architecture for Combating E-Commerce Review Manipulation](https://www.conf42.com/Machine_Learning_2025_Satyanandam_Kotha_fraud_architecture_detection) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
