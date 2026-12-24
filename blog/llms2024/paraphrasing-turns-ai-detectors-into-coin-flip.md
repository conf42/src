# Paraphrasing turns AI text detectors into a coin flip

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/paraphrasing-turns-ai-detectors-into-coin-flip

In short: Aldan Creo (Accenture) at Conf42 LLMs 2024 on how AI text detectors work, from GLTR to Binoculars and watermarks, and why paraphrasing beats them.

The tools that promise to spot ChatGPT homework are weaker than their marketing suggests, and the reason is in how they work. At Conf42 LLMs 2024, Aldan Creo, Technology Research Specialist at Accenture, walks through the main families of AI text detectors from scratch and then shows why a good paraphrase drops their accuracy towards chance.

The title is a provocation, and the talk mostly delivers a clear explainer of detection. The evasion section only makes sense once you know what the detectors are measuring, which is why he asks viewers to sit through the first twenty minutes.

## What is a detector actually looking at?

His starting point is that an LLM is a text predictor, the same idea as your phone keyboard guessing the next word, just bigger. Every detector in the talk exploits that.

**Classifiers** are trained on labelled human and machine text and answer yes or no. OpenAI launched one in January 2023 and later retired it because it was not reliable. He points to Ghostbuster as the current state of the art if you want a classifier.

**White-box analysis** looks at the probability of each token. GLTR colours every word by how likely GPT-2 was to pick it: a wall of green means the model would have written this itself, while human text is full of words the model finds surprising. DetectGPT adds a twist: perturb the text and compare scores. If the original looks far more model-like than its rewrites, a model probably wrote it.

**Watermarking** splits the vocabulary into a red list and a green list and bans the red words during generation. Weak watermarking skips the rule when two tokens almost always go together, so *Barack* can still be followed by *Obama*. A text with lots of red words is human; one with none came from a watermarked model.

## The capybara problem

The most fun section is about context. Ask ChatGPT for a few sentences about a capybara who is an astrophysicist and you get exactly that, which is very likely given your prompt. A teacher reading the result never sees the prompt, so the text looks surprising, and surprise reads as human.

Binoculars tackles this by separating two sources of surprise: the text being unusual, and the text being human. It normalises perplexity by the expected surprise of an LLM on that text, and compares the result with a threshold of 0.85: above is human, below is AI.

## Why paraphrasing wins

Once you know detectors measure token statistics, the attack is obvious: change the tokens. Rewriting has to go deeper than swapping five words, but done properly it works. The figures he shows, from the paper *Can AI-Generated Text be Reliably Detected?*, track a watermark detector: 97% accuracy on the original text, 80% after a PEGASUS paraphrase, 64% with T5 and 57% with a fine-tuned T5.

"If we like paraphrase the text, we make the detector behave as the flip of a coin," Aldan Creo said at Conf42 LLMs 2024.

His tool list includes Quillbot, Grammarly, DIPPER and T5 on Hugging Face, a round trip through another language with DeepL, and his favourite, DeepL Write, because you pick each rewrite yourself.

The manual tricks follow from the detection mechanics. Tell the model who you are and how you write. Ask for active voice. Feed it very specific facts. Outline the structure, or write the opening yourself so it copies your style. Try other models and other languages, since detectors lose accuracy outside English. Avoid famous quotes and boilerplate legal text, which look machine-made to a detector because every token is predictable. And spend your rewriting effort on the opening, since many detectors only scan the first paragraph or two to save compute.

## Humans are no better

Reading for clues helps a little: a teenager writing like a PhD, the wrong dialect, a hallucinated fact or bad maths. But he is blunt about human judgment, saying that "human annotators are horrible, are really bad at detecting generated text". He closes with the view that detection will only get harder as models improve, and leaves the ethics for another talk.

## Who should watch

Teachers, trust-and-safety teams and anyone asked to buy an AI detector should watch it to understand what those tools can and cannot do. It is beginner-friendly: no maths beyond the idea of probability.

## Related Conf42 talks

- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations), also at Conf42 LLMs 2024.
- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security).
- Daniel Pries on [how you can trick your company into hiring ChatGPT](https://www.conf42.com/Prompt_Engineering_2024_Daniel_Pries_chatgpt_hiring_trick).

[Watch Aldan Creo's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Aldan_Creo_chatgpt_without_caught)

[Watch the talk on YouTube](https://youtu.be/IZSGBQd702A).

## Watch the talk

[How to use ChatGPT without getting caught](https://www.conf42.com/Large_Language_Models_LLMs_2024_Aldan_Creo_chatgpt_without_caught) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
