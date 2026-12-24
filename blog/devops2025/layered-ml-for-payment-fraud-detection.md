# Payment fraud defence needs three kinds of model, plus biometrics

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/layered-ml-for-payment-fraud-detection

In short: Vinod Upputuri of Mastercard at Conf42 DevOps 2025 on layered fraud detection: supervised, unsupervised and deep models, biometrics, synthetic IDs and NLP.

Fraud teams fight two errors at once: the stolen card that gets through, and the honest customer whose dinner payment gets declined. At Conf42 DevOps 2025, Vinod Upputuri, a senior software engineer at Mastercard with more than 11 years in the financial domain, laid out how a layered AI system attacks both, from detection models to behavioural signals to phishing filters.

It's a compact talk, about a quarter of an hour, built as a tour of techniques with headline results for each. It's an architecture overview, not a code walkthrough.

## Why false positives are half the problem

Vinod's framing is that false positives deserve as much attention as missed fraud. Declined legitimate transactions disrupt customers, while missed fraud costs money; both erode trust, which he calls the essential asset in finance. The abstract sums up the headline results: 97% accuracy in real-time threat detection and false positives down by 63%.

## Three model families, three jobs

The detection section splits the work by what each model family is good at:

- **Supervised learning** trains on labelled historic transactions to recognise known fraud patterns and works in real time, stopping a fraudulent transaction before it completes.
- **Unsupervised learning** finds irregularities in unlabelled data, which is how you catch tactics nobody has labelled yet. Vinod credits it with a 42 percent improvement in fraud identification rate.
- **Deep neural networks** examine over 10,000 data points per transaction within milliseconds, and he credits them with a 76 percent reduction in card-present fraud.

The useful takeaway is the division of labour. Supervised models know yesterday's fraud, unsupervised ones flag today's oddities, and deep models find patterns too subtle for either.

## The latency budget is the product

All of that has to run inside a payment flow. Vinod describes a real-time system handling 100,000 transactions per second with analysis under 50 milliseconds, running around the clock with constant monitoring and instant alerts. For a DevOps audience, that's the interesting constraint: a fraud model that needs a second is a fraud model nobody can deploy in the authorisation path.

## Watching how you type, not just what you buy

Prevention adds signals beyond the transaction itself. Behavioural biometrics look at typing rhythm, mouse movement and scrolling habits to keep authenticating a user throughout a session; a sudden change in typing pattern mid-transaction is a flag. Device fingerprinting checks the operating system, hardware and IP address for unfamiliar devices. Together, he says, they cut account takeover attempts by 89 percent.

Two more layers round it out. Synthetic identity detection cross-checks data like social security numbers and credit history across sources to catch fabricated identities, with a 94 percent success rate cited. NLP scans over a million daily interactions for phishing signals such as urgent calls to action, blocking 98 percent of attempts per the talk.

## Implementation is compliance plus teamwork

The closing section is about rollout: regulatory compliance and transparency first, user experience protected, continuous learning so models keep up with new tactics, and cross-functional work between IT, security and business units. Reported outcomes include 91 percent customer satisfaction and fraud investigations down 73 percent.

## Who should watch

Engineers joining a payments or risk team who want a one-sitting map of the fraud stack, and platform engineers who will have to host these models under tight latency budgets. The figures are the speaker's headline results, presented without methodology, so treat them as orientation rather than benchmarks.

## Related Conf42 talks

- Sandeep Katuri's [AI-Powered Fraud Detection in Cloud-Native Digital Payments: Real-Time Security and Future Innovations](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) covers the cloud-native deployment side.
- Sridhar Muthineni's [AI-Driven Fraud Detection & Personalization in Scalable Go Fintech Systems](https://www.conf42.com/Golang_2026_Sridhar_Muthineni_driven_fraud_detection) builds it in Go.
- Ndubuisi Obirije's [Impact of AI in detecting and monitoring fraudulent payments from social engineering](https://www.conf42.com/Incident_Management_2024_Ndubuisi_Obirije_30_ai_fraudulent_payments) focuses on the social engineering angle.

[Watch Vinod Upputuri's talk](https://www.conf42.com/DevOps_2025_Vinod_Upputuri_ai_fraud_machine)

[Watch the talk on YouTube](https://youtu.be/nrYea0jegoo).

## Watch the talk

[AI-Powered Fraud Detection: Revolutionizing Financial Security with Advanced Machine Learning Techniques](https://www.conf42.com/DevOps_2025_Vinod_Upputuri_ai_fraud_machine) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
