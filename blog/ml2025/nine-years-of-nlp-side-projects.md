# What a decade of scrappy NLP side projects teaches about AI

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/nine-years-of-nlp-side-projects

In short: Microsoft engineer Aroma Rodrigues at Conf42 Machine Learning 2025 replays her open source NLP projects, from blame parsers to SNLI bullshit detectors.

If you want to see how fast NLP moved, look at what one curious engineer had to hand-build in 2018 versus what an LLM does for free now. Aroma Rodrigues, a software engineer at Microsoft and a regular on the PyCon circuit, used her [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) talk to replay about ten of her open source projects, from shoes for the visually impaired to a contradiction detector for friends who are "15 minutes away".

It is a story talk, not a tutorial. Each project gets the goal, the method of its day, what went wrong, and what she would do with today's tools. That last part is what makes it useful.

## No dataset? Make one, then let an LLM make more

Her 2018 project at PyCon India tried to read terms and conditions for you: extract obligations, permissions and risks, and highlight the risky lines in red. The idea came from work on retirement accounts at Fidelity Investments, where legal rules and machine-readable rules lived side by side with no mapping between them. The problem was the usual one: no labelled data. She hand-annotated sentences into an SNLI-style dataset from first principles, which was far too small to train a strong classifier. Her modern fix: use those sentences to prompt an LLM, or have an LLM generate thousands of synthetic examples to train a better one.

## Parsing blame before transformers

The 2019 PyCon South Africa project went after misinformation in noisy, multilingual WhatsApp forwards, aiming to trace who was being blamed rather than only flag what was fake. With little training data, she leaned on spaCy and NLTK: part-of-speech tagging, dependency parsing, active versus passive voice, entity and emotion tracking, and a linguistic path model of blame. Verification used keyword extraction, a news API to cross-check coverage, reverse image search and fact-checking sites. Hand-written parse patterns are tedious, and she says plainly that LLMs now offer much richer context for this.

A related 2020 project measured gender bias in children's educational materials using little more than pronoun counts, entity-to-gender mapping and adjective associations, a reminder that dictionary-and-score methods still find real patterns.

## A bullshit detector built on SNLI

The crowd-pleaser is her PyCon Estonia 2023 talk: spotting when friends contradict themselves. She used SNLI, the dataset of 570,000 human-written sentence pairs labelled entailment, contradiction or neutral, with BERT and GPT-2 embeddings feeding a new classifier. A pair of headlines about Bernie Sanders, one calling his victories grand and one modest, scored as a light contradiction. Her argument for why this still matters: checking whether a new instruction contradicts an earlier one is exactly what you want from an LLM, and it helps with hallucinations and contradictory news.

## Poking at generative models with honest test cases

The 2024 PyCon US project, written during a week waiting at home for a visa, asked which jobs AI would take. She tested image generation on descriptions of character actors from a Kaggle dataset, a forensic sketch artist's job in miniature. Vague descriptions produced wrong faces; very descriptive ones came close. Captions for her travel photos from China were factual and flat, focusing on a passing car instead of the colourful street. A virtual try-on experiment after watching Clueless produced mostly odd results. Her 2023 tests of ChatGPT with riddles found it improved a lot once told it was in riddle mode, but struggled then with word problems, Venn diagrams and sensory experiences like hearing an egg crack.

## Where it started: ultrasound shoes

The oldest project, from 2016, was a pair of shoes with ultrasonic sensors that detected obstructions in front, behind and to the sides, sending data over Bluetooth to an Android app built with MIT App Inventor and PhoneGap. Feedback came as voice through a headset; she would now want haptics. Her closing point fits the whole talk: synthetic data from LLMs is great for creative tasks where factual accuracy isn't the goal, like tautologies, metaphors or photo captions.

## Who should watch

Python developers who want project ideas, early-career engineers wondering whether side projects are worth it, and anyone teaching NLP who needs a before-and-after of classic parsing versus LLMs. If you want one technique explained thoroughly, this deliberately skims.

## Related Conf42 talks

- [Multilingual natural language processing using Python](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing), Gajendra Deshpande (KLS Gogte Institute of Technology), Conf42 Machine Learning 2021
- [Topic modelling for text documents using NLP techniques](https://www.conf42.com/Machine_Learning_2024_Akshay_Jain_topic_modelling_text), Akshay Jain (Innovate), Conf42 Machine Learning 2024
- [Synthetic data in AI: privacy, efficiency and accuracy](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pradeep_Kumar_Vattumilli_synthetic_data_ai), Pradeep Kumar Vattumilli, Conf42 SRE 2025

[Watch Aroma Rodrigues's talk](https://www.conf42.com/Machine_Learning_2025_Aroma_Rodrigues_imagination_source_journey)

[Watch the talk on YouTube](https://youtu.be/mBOzULTcWlg).

## Watch the talk

[The Limits of Imagination : An Open Source journey](https://www.conf42.com/Machine_Learning_2025_Aroma_Rodrigues_imagination_source_journey) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
