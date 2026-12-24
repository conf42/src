# Harmful-content moderation at scale lives or dies on the pipeline

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/harmful-content-moderation-is-a-pipeline

In short: Gcore ML engineer Georgina Tryfou at Conf42 Machine Learning 2025 on a modular, privacy-first AI pipeline that catches CSAM and abuse in video.

A moderation model that is 99.999% accurate can also be completely useless, because harmful content is so rare that "everything is fine" scores that well. At [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025), Georgina Tryfou, a machine learning engineer at Gcore who builds real-time AI systems for video and speech, walked through how her team detects child sexual abuse material and other high-risk content, and why most of the hard work sits around the models.

It is a systems talk with an ethics spine. No code, but a full pipeline diagram, the failure modes that shaped it, and the privacy rules baked in from the start.

## Four problems before you write a line of model code

Tryfou lists them plainly. Class imbalance: the positives are vanishingly rare, so it has to be handled in system design, training and monitoring, not patched at the end. Volume: a ten-minute HD video can be 500 MB or more, and YouTube alone takes in over 500 hours of video a minute. Privacy: GDPR and plain ethics mean you can't hoover every upload into a central server. And adversaries: abusive content hidden behind innocent-looking cat memes, translucent overlays, TikTok-style filters, even tucked into the audio track with steganography. Static, surface-level features don't survive that.

## Decide what to scan before you scan it

The pipeline starts with a trigger, and this is the part worth stealing. Random sampling covers stored libraries. Metadata triggers fire on things like a sudden spike of uploads from one account or a filename resembling known hashes. Customer signals feed in post-publish moderation requests. Scanning less, but smarter, cuts cost and preserves privacy at the same time, which is a rare two-for-one.

Behind it sits a task engine on Celery (a distributed task queue), which prioritises by urgency, retries failed steps and balances across workers. A live-stream segment that needs a verdict within five seconds jumps ahead of a batch job. Jobs are sharded by modality, so vision, audio and sequence models scale independently. A preprocessing layer then splits video into short segments, normalises audio, re-encodes odd codecs and deduplicates content already scanned.

## An ensemble, then a decision you can explain

Inference runs several models in parallel: CNN frame classifiers fine-tuned on stricter data than typical NSFW filters, a Whisper-style transcription pipeline with keyword spotting, and lightweight temporal models (GRU or 3D CNN) for actions that unfold over five or ten seconds. Each returns its own score and tag. A post-processing layer fuses them, either with score aggregation or a meta-classifier, and enriches with metadata like title and spoken language. One rule she mentions: down-weight NSFW scores when a video is clearly educational, such as an anatomy lecture.

The decision layer then flags for human review, auto-blocks, alerts the customer or logs silently for borderline cases, and it stores a decision trace: which model outputs contributed, when and why. Everything is loosely coupled, so a single component can be swapped without breaking the rest.

## Privacy is a design input

Original media is discarded after scanning; only tags, scores and timestamps are kept, and only when a flag is raised. Scanning is consent-based, retention follows regional law, and deployments differ by jurisdiction. Tryfou also admits an early model disproportionately flagged videos with darker lighting or skin tones; the team retrained on more balanced data and added bias-detection hooks to validation.

What's next, per the talk: running detection on CDN edge nodes, region-aware thresholds and model variants, models trimmed under 200 MB for edge servers, and customer dashboards for reviewing events and tuning thresholds. She is clear these are in active development and early rollout.

## The lessons are the best five minutes

Orchestration is key, because without queues, retries and monitoring the models fall over under load. False positives erode customer trust, so threshold tuning is product work. A queue once failed silently and nothing ran for hours, hence the emphasis on logging and fallbacks. And trust comes from transparency, not perfection.

## Who should watch

Anyone building trust-and-safety tooling, video or audio ML pipelines, or any classifier where the positive class is tiny and the cost of a miss is huge. If you want model architecture details, this stays at the block-diagram level.

## Related Conf42 talks

- [Building an ML automoderation system for LLM-augmented online platforms](https://www.conf42.com/Large_Language_Models_LLMs_2026_Andrei_Shcherbinin_moderation_safety_platforms), Andrei Shcherbinin (Social Discovery Group), Conf42 Large Language Models 2026
- [Optimizing real-time AI inference at the edge](https://www.conf42.com/Golang_2025_Murali_Krishna_Reddy_Mandalapu_ai_inference_edge), Murali Krishna Reddy Mandalapu (Renesas Electronics), Conf42 Golang 2025
- [Leveraging machine learning to create a reliable anti-fraud system](https://www.conf42.com/Prompt_Engineering_2024_Pavel_Zapolskii_machinelearning_antifraud_systems), Pavel Zapolskii (Exness), Conf42 Prompt Engineering 2024

[Watch Georgina Tryfou's talk](https://www.conf42.com/Machine_Learning_2025_Georgina_Tryfou_moderation_scalable_safety)

[Watch the talk on YouTube](https://youtu.be/9WMzs4UCyyY).

## Watch the talk

[Fighting Harmful Content with AI: Scalable Moderation for Real-World Safety](https://www.conf42.com/Machine_Learning_2025_Georgina_Tryfou_moderation_scalable_safety) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
