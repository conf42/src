# Every bank call analysed, not sampled, on serverless AWS

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/serverless-call-center-analytics-on-aws

In short: Neha Thakur (AWS) at Conf42 Machine Learning 2025 builds a serverless pipeline that turns bank calls and chats into sentiment and topic dashboards.

Most contact centers learn what went wrong on Monday sometime around Tuesday night. At Conf42 Machine Learning 2025, [Neha Thakur](https://www.conf42.com/Machine_Learning_2025_Neha_Thakur_insights_financial_customer), Associate Solutions Architect at AWS in London, shows a serverless pipeline that transcribes every call, reads every chat, and puts sentiment and topics on a dashboard within minutes. No sampling, no manual QA queue.

It's a reference architecture with a live console demo, aimed at banks and fintechs. If you have ever wired S3 events to Lambda, you already know half of it. The interesting half is what she bolts on top.

## The bank call center, hour by hour

Neha opens with a day in a bank's contact center. At 9:00 a surge of calls arrives and nobody knows why. By 11:00 agents sense a pattern but can't prove it. At 2:00 the quality team is still reviewing yesterday's calls. At 4:00 management sees the metrics sliding with no root cause in sight.

Her point is that the data was there the whole time, sitting in recordings and chat logs nobody had time to read. Repeat calls about the same issue are the cost of that blindness: each one is a problem that could have been fixed earlier.

## S3 events all the way down

The architecture is a chain of event triggers, and that is its charm:

- Audio files and their metadata JSON land in an S3 bucket.
- The upload triggers a Lambda that calls Amazon Transcribe.
- The transcript lands in another S3 folder, which triggers a second Lambda.
- That Lambda sends transcripts and chat logs to Amazon Comprehend for sentiment and topic modeling.
- The combined output goes to Amazon QuickSight for dashboards, with Athena available for SQL straight on the bucket.

In the demo, Comprehend tags one conversation as negative with a 99.5% confidence score, and a topic modeling job pulls out ten topics with their related terms. The QuickSight board covers 61 sample conversations: sentiment distribution, sentiment by account type, dominant topics, and per-agent performance.

Nothing waits on a schedule. A call recording arrives, analysis starts. Neha's pitch for serverless is the familiar one, put plainly: no capacity planning, scale with volume, pay for processing time and nothing else.

## Dashboards that change behaviour

The part worth stealing is what the dashboards are for. If one topic, say opening or closing an account, dominates the calls, write an FAQ so customers can serve themselves and the phone stops ringing. If one agent's conversations trend negative, that's a training conversation, not a mystery.

She also shows QuickSight generating an executive summary and a "data story" from selected visuals, which she pitches at whoever reports to leadership at the end of the month or quarter. Whether your CFO wants a machine-written narrative is between you and your CFO.

## Security is in the diagram, not the appendix

For a bank, the pipeline is only as good as its controls. Neha walks through them: S3 encryption at rest, encryption in transit, AWS KMS for key management, tightly scoped IAM roles per Lambda, Transcribe's ability to identify and redact sensitive information, CloudTrail for audit logs, and services running inside your VPC. None of it is exotic. All of it is the reason the compliance team will sign off.

## Who should watch

Engineers at banks, insurers or any regulated business with a contact center, especially if your current "analytics" is a supervisor listening to five random calls a week. It's also a tidy example of composing managed AI services without training a single model. If you want custom models or on-prem speech recognition, this isn't that talk.

## Related Conf42 talks

- [Sujit Kumar on incident-ready contact centers](https://www.conf42.com/Incident_Management_2025_Sujit_Kumar_contactcenters_automation_scale) takes the same call center and asks what happens when things break.
- [Vishal Khadake on NLP for incident management](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language) applies sentiment analysis to a very different kind of complaint.
- [Pratim Bhosale on speech-to-text with Go and Whisper](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper) is the do-it-yourself version of the transcription step.

[Watch Neha Thakur's talk](https://www.conf42.com/Machine_Learning_2025_Neha_Thakur_insights_financial_customer) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/2N6e7lYQTK4).

## Watch the talk

[AI-Powered Customer Insights for Financial Services](https://www.conf42.com/Machine_Learning_2025_Neha_Thakur_insights_financial_customer) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
