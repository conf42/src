# How a 512-neuron layer hides over 100,000 features

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/llms2024/superposition-more-features-than-neurons

In short: Boluwatife Ben-Adeola at Conf42 Large Language Models (LLMs) 2024 on superposition, the reason LLMs represent more features than they have neurons

If every feature a language model knows needed its own neuron, GPT-2 small would run out of room long before it ran out of English. At Conf42 Large Language Models (LLMs) 2024, independent AI researcher Boluwatife Ben-Adeola explained superposition, the hypothesis that networks pack far more features than they have dimensions by betting that most features are rarely active at the same time, and how sparse autoencoders pull those features back out.

It is a conceptual walkthrough of mechanistic interpretability, built on Anthropic's published work, with no code and a lot of careful definitions. A good first talk on the topic if calling the model a black box has started to feel like an excuse.

## Three claims about what is inside

Mechanistic interpretability, as he frames it, pushes back on the idea that neural networks are inscrutable magic with linear algebra. It looks at representations: what a model has learned to look for in its inputs, and how that information is carried through the layers. The school of thought he presents makes three claims. Representations are decomposable into discrete features, those features combine linearly, and the *feature* is the unit worth studying.

Decomposability is the weak claim; any network that generalises to a purple triangle it never saw is composing things it learned. Linearity is the strong one. "Linearity is a very particular statement about how different entities interact," Boluwatife Ben-Adeola said at Conf42 Large Language Models (LLMs) 2024. Being a vector of numbers does not make a representation linear. His counterexample packs a red value and a blue value into one number by abusing decimal places and a floor operation: perfectly valid, perfectly nonlinear, and miserable to reverse-engineer. The evidence for linearity starts with the well-known 2013 result on word vectors, where the offset between uncle and aunt matches the one between man and woman, and extends to work showing that even abstract functions, such as noticing that the prompt is a game of words and opposites, show up as directions.

Why care? Linear composition narrows an enormous space of possible encodings down to one we understand very well. That helps diagnostics, and he does not shy away from where it leads: from reading a model's state to steering it.

## The puzzle: too few neurons

Lossless linear encoding wants one orthogonal direction per feature. Redness, blueness, squareness and triangle-ness need four. But GPT-2 small has on the order of 100,000 neurons and almost certainly encodes more than 100,000 features, because it is modelling language. Something has to give.

## Superposition trades noise for capacity

The superposition hypothesis says networks give up perfectly orthogonal directions and squeeze in more features than dimensions, accepting a little interference. It works because of sparsity: of all the features worth knowing, only a few show up in any one input. In the toy models he walks through, a network with no sparsity sticks to representing two features in two dimensions, while at 80% and 90% sparsity it starts packing in more. When a single feature is active, the small leakage onto other directions gets switched off by the nonlinearities. When two features fire together, the interference can add up to look like a third feature that is not there at all. Relative importance matters too: given one spare direction, a model would rather know which language the text is in than whether it is in the past tense.

## Getting the features back out

The 2023 paper he covers takes a one-layer transformer and trains a sparse overcomplete autoencoder on its 512-dimensional MLP layer. Overcomplete means the hidden layer is much wider than the input, so the model's compressed features have room to spread out. Sparse means each feature is pushed to light up a single unit, which is purely for our benefit as readers. The largest runs went up to about 131,000 features. "They were able to extract way over 100,000 reasonable features," he said, from a layer that would have 512 if nothing strange were going on. Examples include a feature that fires on Arabic script and one that fires on DNA sequences. Along the way he offers a working definition: a feature is a property a model would give its own neuron if it had enough neurons.

The next step, as he sees it, is scaling these autoencoders to much larger models.

## Who should watch

ML engineers who use LLMs every day and want a mental model of what the activations mean, and anyone about to read Anthropic's interpretability papers who wants the vocabulary first. Skip it if you want benchmarks or tooling; this is the theory.

## Related Conf42 talks

- Logesh Kumar Umapathi on [reasoning and planning abilities of language models](https://www.conf42.com/Machine_Learning_2023_Logesh_Kumar_Umapathi_reasoning_planning_abilities_language_models) at Conf42 Machine Learning 2023.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at the same event.
- Marcin Szymaniuk on [what nobody tells you about AI chats in business](https://www.conf42.com/Large_Language_Models_LLMs_2024_Marcin_Szymaniuk_ai_chats_business), where the same king-minus-man vector arithmetic meets real property listings.

[Watch Boluwatife Ben-Adeola's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Boluwatife_BenAdeola_superposition_feature_representations)

[Watch the talk on YouTube](https://youtu.be/0xpgLo4-cX4).

## Watch the talk

[Superposition in LLM Feature Representations](https://www.conf42.com/Large_Language_Models_LLMs_2024_Boluwatife_BenAdeola_superposition_feature_representations) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
