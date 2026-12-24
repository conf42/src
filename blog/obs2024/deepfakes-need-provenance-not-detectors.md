# Deepfake detectors alone won't save us, says Block's Raj Kollimarla

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/obs2024/deepfakes-need-provenance-not-detectors

In short: Raj Kollimarla (Block) at Conf42 Observability 2024 on why fighting deepfakes takes detection, provenance, regulation and media literacy working together

A classifier that spots fake videos is a fine thing, until the next model generation makes its training data obsolete. At Conf42 Observability 2024, Raj Kollimarla, Lead Machine Learning Engineer at Block, argues that deepfakes are a problem no single discipline can solve: detection models, content provenance, regulation and media literacy each cover a gap the others leave open, and they only work when they are built together.

It is a conceptual talk, not a code walkthrough. Expect a framework and a tour of approaches, aimed at engineers who want the shape of the problem before picking tools.

## Where does generative AI fit?

Raj starts by placing generative AI in the wider field. You can slice AI by technique (classic machine learning versus deep learning), by data dependency (supervised, unsupervised, semi-supervised) or by goal: discriminative models that tell groups of data apart, and generative models that make new data. LLMs and image, video and 3D generators sit in the second bucket, built as transformer-based foundation models that learn the statistics of their training data and generate from prompts.

He then picks three industries where the impact is already concrete. In drug discovery, models narrow the huge space of candidate molecules so scientists synthesise and test far fewer. In architecture and design, a model fed a building's constraints proposes candidate designs in seconds rather than months. And in media, an AI-generated image won a Sony photography award before its origin came out.

## Why are deepfakes harder now than in 2018?

He defines deepfakes as hyper-realistic fabrications: content that looks human-made at first glance, with inconsistencies that get harder to spot every release. The risks run from the personal (a cloned voice calling your bank to move money) to the societal (misinformation, fake news, copyright disputes over voices used without consent).

His demo is the well-known Jordan Peele and Barack Obama video, about six years old at the time. It still convinces, and that is the point: "six years in the field of generative AI is almost like a lifetime", Raj said at Conf42 Observability 2024. Producing something like it today needs a reasonably fast computer and a browser, no special hardware and no Jordan Peele.

## What can the technology itself do?

Detection is the first line. Supervised detectors need large human-labelled sets of real versus generated content, which is expensive and increasingly unreliable when humans themselves can't tell the difference. Raj describes methods that lean on the context around a piece of content instead, such as the title and metadata a video is posted with, rather than hand-made labels. And there are dedicated architectures: he names XceptionNet, a convolutional network variant, combined with vision transformers for feature extraction.

## Provenance versus verification

The most useful distinction in the talk is between two questions. Provenance is about origin: who created this, when, how, and who owns it. Verification is about the content itself: is it original or modified, authentic or fake, internally consistent or not. Industry efforts such as C2PA, the Coalition for Content Provenance and Authenticity, define a common metadata format attached to content, checked with open tooling.

The weakness is obvious to anyone who has handled signed artefacts: "someone who is motivated enough can actually mess with the cryptographic signatures", he said. His proposal is to anchor that provenance metadata in a blockchain or other distributed ledger, so the record of origin rests on consensus rather than on one central authority that can be tampered with.

## Media, consumers and lawmakers

The non-technical pillars get equal weight. Media outlets should do first-party verification, checking a viral clip's origin before publishing it. Consumers should give social media content less weight than authenticated sources. And regulation is moving: Raj counts 14 US states that had introduced some form of deepfake legislation by early 2024, with elections driving the pace. Most of those frameworks assume a way to track content authenticity exists, which loops back to provenance.

His conclusion is that these approaches fail in silos. Regulators need the ledger, the ledger needs standards, standards need detection research, and all of it needs funding incentives so security keeps pace with generation.

## Who should watch

Engineers and product people new to deepfake defence who want a map of the options, and anyone building trust and safety tooling who needs the provenance-versus-verification vocabulary. If you are after benchmark numbers for detectors, this isn't that talk.

## Related Conf42 talks

- Manuel Heinkel and Puria Izady on [generative AI security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Manuel_Heinkel_Puria_Izady_generative_ai_security) at Conf42 Large Language Models 2024.
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security).
- Giriprasad Manoharan on [AI for fraud detection](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection) at the same event.

[Watch Raj Kollimarla's talk](https://www.conf42.com/Observability_2024_Raj_Kollimarla_navigating_challenges_maximizing)

[Watch the talk on YouTube](https://youtu.be/_kLlaYeN3Ko).

## Watch the talk

[Navigating Observability Challenges: Maximizing Generative AI Potential and Mitigating Deep Fake Risks](https://www.conf42.com/Observability_2024_Raj_Kollimarla_navigating_challenges_maximizing) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
