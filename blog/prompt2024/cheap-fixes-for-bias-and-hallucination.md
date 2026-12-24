# Retraining is the expensive fix for bias, prompts are the cheap one

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/cheap-fixes-for-bias-and-hallucination

In short: Parvin Gasimzade (Amazon) at Conf42 Prompt Engineering 2024 on few-shot, chain of thought and MRKL as low-cost fixes for bias and hallucination

Most advice on AI bias ends with retrain the model on better data, which is sound and expensive. Parvin Gasimzade, Tech Lead at Amazon, used his Conf42 Prompt Engineering 2024 talk to lay out both sides: what causes bias and hallucination, the data-level fixes, and then three prompt techniques (few-shot examples, chain of thought and MRKL) you can try the same afternoon.

It is a clear, paper-referenced introduction of about 20 minutes. If you know the Attention Is All You Need lineage and the chain of thought paper, the value is in how he connects them to ethics, not in new research.

## Where do bias and hallucination come from?

He starts by asking ChatGPT to define an LLM, and asks you to remember two phrases from its answer: generate human-like text, and trained on vast amounts of data. Both explain the trouble. Models from the 2017 transformer paper to GPT-3, with its 175 billion parameters, learn from books, websites, Wikipedia and forums like Reddit, which are not reliable sources and carry their own misinformation and bias.

Bias he defines as systematic errors that treat some groups unfairly, with the well-known face recognition example: trained mostly on lighter-skinned faces, a model has higher error rates on darker skin tones. The sources are imbalanced training data, model design and feature selection, subjective labelling by annotators, and biased user input that ends up in retraining data. The cost is unfair treatment and lost trust.

Hallucination is the model producing incorrect or fabricated information. Low-quality data, missing context, and language the model struggles with, such as sarcasm, idioms and cultural references, all push it to fill the gaps by making things up.

## The data-level fixes, and their price tag

For bias: diverse datasets that cover the demographics you serve (a medical assistant needs data from diverse patients and conditions), fine-tuning and debiasing, bias audits, algorithm transparency, and regular updates as social norms shift. For hallucination: high-quality data, contextual training on domain language, fine-tuning on verified domain data, external knowledge sources such as a database to check facts, and continuous learning from user interaction.

Then the pivot of the talk. Parvin Gasimzade said at Conf42 Prompt Engineering 2024: "all the previous methods we discussed for both minimizing the bias and reducing hallucinations is not scalable and cost efficient as they require retraining, fine tuning". Prompt techniques, by contrast, are quick to implement and quick to try.

## Three prompt techniques he recommends

**Zero-shot and few-shot.** Zero-shot relies purely on what the model already knows. One-shot adds a single example, few-shot several, and his illustration is the English-to-French translation from the GPT-3 paper. He suggests few-shot wherever labelled data is scarce, for example classifying emails with a handful of examples.

**Chain of thought.** From the Google research paper: show the model a worked example with step-by-step reasoning instead of just the answer. His walk-through uses the paper's maths problem: with standard prompting the model gets the new problem wrong; with a reasoning example it gets it right. Asking the model to think step by step reduces hallucination on multi-step tasks.

**MRKL.** Modular Reasoning, Knowledge and Language, from AI21 Labs, connects the model to external tools and knowledge sources. Real-time weather, live stock prices and a calculator are his examples: the model parses the user's input and passes parameters to a calculator through an API, instead of guessing at complex arithmetic it handles badly. If that sounds like tool calling, it is, and this paper is one of its ancestors.

## What should teams take away?

His takeaways are principles more than recipes: ethical AI means fairness, transparency and accountability; prompting is a practical lever against bias and hallucination; the work is continuous, with ongoing evaluation and diverse perspectives; and organisations have to commit to it. The reference list, five arXiv and OpenAI papers, is a decent reading list on its own.

## Who should watch

Engineers and product people who need a grounded explanation of where bias and hallucination come from, and a starting set of techniques with sources. Practitioners already running evals and retrieval in production will find it introductory.

## Related Conf42 talks

- Hilik Paz on [model-based input validation](https://www.conf42.com/Prompt_Engineering_2024_Hilik_Paz_modelbased_input_validation) at the same event.
- Tomas Fernandez on [testing LLM applications](https://www.conf42.com/Prompt_Engineering_2024_Tomas_Fernandez_llm_testing_applications) at the same event.
- SantoshKumar Pulijala on [ethics of AI in educational technology](https://www.conf42.com/Prompt_Engineering_2024_SantoshKumar_Pulijala_ethical_challenges_privacy) at the same event.

[Watch Parvin Gasimzade's talk](https://www.conf42.com/Prompt_Engineering_2024_Parvin_Gasimzade_ethical_ai_bias)

[Watch the talk on YouTube](https://youtu.be/1PrYq3d-QQ4).

## Watch the talk

[Ethical AI Through Prompt Engineering: Mitigating Bias and Reducing Hallucinations in Conversational Systems](https://www.conf42.com/Prompt_Engineering_2024_Parvin_Gasimzade_ethical_ai_bias) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
