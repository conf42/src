# The NLP building blocks behind every cloud-native text feature

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/nlp-building-blocks-for-cloud-native-apps

In short: Mohit Mittal of NASCO at Conf42 Cloud Native 2025 tours NLP from the Turing test to GPT-4, covering tokenization, tagging, NER, sentiment and deployment.

Before you call an LLM API, it helps to know what happens to your text on the way in. At Conf42 Cloud Native 2025, Mohit Mittal, lead system architect at NASCO, gave a tour of natural language processing from rule-based systems to GPT-4, focusing on the components every text feature still relies on: tokenization, part-of-speech tagging, named entity recognition, preprocessing and sentiment analysis.

It is an overview talk, and a good one to send a colleague who joined from the backend side and keeps hearing "tokens" in standups.

## A short history in one slide

Mohit starts with why language is hard for machines: ambiguity, context, idioms and variation. The history runs from Alan Turing's 1950 test through brittle rule-based systems to the data, compute and machine learning that made NLP practical over the past two decades. The model lineage follows: Word2Vec in 2013 with vector word representations, transformer models such as BERT and GPT-3, then GPT-4 in 2023 with better contextual reasoning. Zero-shot and few-shot learning let models handle new tasks without retraining.

The talk also spends a slide on market growth and healthcare's share of it, with figures you can take or leave; the technical sections are the reason to watch.

## Four steps up the ladder

Mohit lays out the core pipeline as a ladder:

- **Tokenization** splits text into words, subwords or characters. Word-based splitting struggles with compound words; subword methods like byte pair encoding and WordPiece break words into meaningful pieces so unknown words still get handled; character-level splitting suits languages such as Chinese.
- **Part-of-speech tagging** labels nouns, verbs and adjectives. His example is "run": a noun in "a morning run", a verb in "I run every day".
- **Named entity recognition** finds people, places, organisations and dates. In a sentence saying Apple Inc. is headquartered in California, NER marks Apple Inc. as a company and California as a location.
- **Preprocessing** cleans text: stop-word removal, lowercasing, handling misspellings.

The choice of tokenizer affects both accuracy and efficiency, which is worth remembering the next time a token count looks bigger than the text.

## Sentiment grew up

Early sentiment analysis used word lists and fell over on sarcasm. Machine learning on labelled datasets improved it, and context-aware models like BERT handle nuance far better. Mohit adds multitask learning for overlapping emotions, multilingual consistency, and hybrid rule-plus-deep-learning systems for sarcasm, which remains the hard case for humans too.

## Generation and the cost of running it

On generation, attention keeps long passages coherent, and techniques such as teacher forcing in training and nucleus sampling at inference reduce repetition. For deployment he lists four concerns: compute and inference latency (optimised decoding helps), data quality, MLOps practices such as automated monitoring for model degradation, and bias detection. His open challenges are factual accuracy, domain specialisation for fields like healthcare and finance, and privacy, where federated learning helps.

## Who should watch

Engineers new to NLP who want the vocabulary in one pass, and architects deciding which parts of a text pipeline to own versus outsource. Experienced NLP practitioners will know most of it already.

## Related Conf42 talks

- Shahzeb Akhtar's [Data-Driven NLP: Quantifying the Revolution from Statistics to Generative AI](https://www.conf42.com/Machine_Learning_2025_Shahzeb_Akhtar_nlp_generative_revolution) covers the same arc with more data.
- Ujjwala Modepalli's [Client-Side NLP: JavaScript Text Analytics for User Behavior Intelligence](https://www.conf42.com/JavaScript_2025_Ujjwala_Modepalli_client_side_nlp) runs NLP in the browser.
- Vishal Khadake's [talk on NLP techniques in Kubernetes-native applications](https://www.conf42.com/Kube_Native_2024_Vishal_Khadake_nlp_kubernetes_applications) puts the pipeline on Kubernetes.

[Watch Mohit Mittal's talk](https://www.conf42.com/Cloud_Native_2025_Mohit_Mittal_nlp_text_processing_analytics)

[Watch the talk on YouTube](https://youtu.be/WG1M3caWOpA).

## Watch the talk

[Revolutionizing Cloud-Native Applications with NLP: The Future of Text Analytics and AI-Driven Language Generation](https://www.conf42.com/Cloud_Native_2025_Mohit_Mittal_nlp_text_processing_analytics) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
