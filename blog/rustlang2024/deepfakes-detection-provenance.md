# Deepfakes need detection, provenance and rules, all three

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/deepfakes-detection-provenance

In short: Raj Kollimarla (Block) at Conf42 Rustlang 2024 on fighting deepfakes with detection models, blockchain provenance, regulation and industry cooperation

Detecting a deepfake is only one third of the answer. At Conf42 Rustlang 2024, Raj Kollimarla, Lead Machine Learning Engineer at Block, lays out a three-part defence: detection models, provenance records, and the rules and habits around them.

A note on scope, since the title mentions Rust: the talk as delivered is about generative AI risk, not Rust code. If you came for crates, you will not find them here. If you came for a clear map of the threat and the countermeasures, you will.

## Generative versus discriminative, in two minutes

Kollimarla starts by contrasting the two kinds of machine learning. Discriminative models learn from labelled data and assign labels to new inputs. Generative models look at unlabelled data, learn its distribution and produce new instances from it. He names generative adversarial networks and the autoregressive models behind GPT as the popular families.

He also gives the upside, so the talk is not all doom: synthetic training data for radiology models where real data is scarce, protein modelling, drug design, and creative uses in graphics, film and games.

## What a deepfake costs you

A deepfake, in his definition, is content from a model that looks real and so enables impersonation. His examples are concrete: a voice that sounds like it is calling from your bank, a celebrity made to say things they never said, a fabricated video used for blackmail, and a fake voice or video used in a video conference to convince colleagues to act on someone's behalf.

His summary of the damage is trust. As deepfakes get more convincing, they undermine the credibility of news media and make it hard to tell what is real.

## Detection helps, but it is a model against a model

On the technology side he lists detection algorithms, deep learning models that look for inconsistencies in facial expression, blinking patterns and lighting, plus multimodal approaches that combine audio and video to improve accuracy. He adds an interesting loop: you can use generative AI to build datasets of real and synthetic media, then train detectors on them to make the detectors more robust.

## Blockchain as a provenance layer

The blockchain part of the talk is five uses of a ledger. On content verification, Kollimarla said at Conf42 Rustlang 2024: "So blockchain can create a digital fingerprint for each piece of content, which is then stored on the blockchain." Anyone can compare a file against the stored hash. Provenance tracking records origin and history. Decentralized trust means no single entity controls verification. Incentives can reward accurate content. And some companies are working on real-time verification of images and video.

He presents this as a promising direction, not a finished product, and shows no numbers or deployments of his own.

## The non-technical half

The talk spends real time on regulation (some US states already have laws that define what can be done with these models), on industry guidelines for responsible use, and on media literacy for newsrooms and the public. He notes that Microsoft and Meta, among others, have signed accords against election-related deepfakes, and calls for shared verification tools, fact-checking partnerships and sustained research. His position is stated plainly: "Ultimately combating deepfakes requires a collaborative effort across various sectors."

## Who should watch

- Engineers at companies where voice or video is part of authentication or customer support.
- Security and trust teams who want one vocabulary for detection, provenance and policy.
- Product teams shipping generative features that need a story about misuse.

Skip it if you want a hands-on detector build. It is a survey, delivered at a conceptual level.

## Pair it with

For the engineering side of putting generative AI into production, [Karan Khanna's talk on Gen-AI and Rust](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) covers speed, safety and scalability. For what makes AI inputs trustworthy in the first place, see [Metin Sarikaya's talk on the common data layer](https://www.conf42.com/Rustlang_2024_Metin_Sarikaya_common_business_layer_importance).

[Watch Raj Kollimarla's talk](https://www.conf42.com/Rustlang_2024_Raj_Kollimarla_generative_secure_creation_ai) on the Conf42 site, or on YouTube below.

[Watch the talk on YouTube](https://youtu.be/HE28NMd-TV0).

## Watch the talk

[Navigating Generative AI and Its Risks: Leveraging Rust for Secure Content Creation](https://www.conf42.com/Rustlang_2024_Raj_Kollimarla_generative_secure_creation_ai) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
