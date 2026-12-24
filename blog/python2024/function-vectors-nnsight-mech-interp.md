# Can you copy the idea of opposite out of an LLM and paste it elsewhere?

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/function-vectors-nnsight-mech-interp

In short: Boluwatife Ben-Adeola at Conf42 Python 2024 on mechanistic interpretability with NNsight, reproducing function vectors with causal interventions

Feed a language model `old: young, awake: sleep, dark:` and it knows you are playing opposites. Now take the activation it built for that game, average it, and add it to a model that has only been told `encode:`. Does it say `decode`? At Conf42 Python 2024, independent AI researcher Boluwatife Ben-Adeola walked through exactly that experiment, from the function vectors paper, using the NNsight library, and showed what the Python actually looks like when you poke at a large model's insides.

It is a research talk with code, aimed at Python developers curious about mechanistic interpretability rather than at people who already do it.

## Why look inside at all?

He starts with two premises: neural networks solve an increasing number of important tasks, and it would be at least interesting, and probably important, to know how. Interesting because, as Boluwatife Ben-Adeola said at Conf42 Python 2024, "these models arrive at solutions that no person could write a program for." Important because anything powerful enough to sit in strategic places in society needs some transparency before people can trust it.

Mechanistic interpretability (mech interp) is the branch that goes granular: build a causal model of how discrete components, an attention head, an MLP layer, an embedding, produce an observed behaviour. The tool he picks from the kit is the causal intervention. Treat the network as a computational graph of unknown nodes, settle on a behaviour you care about, perturb one node, and watch whether the output changes. If it does, the node is on the critical path and worth drilling into. If not, ignore it.

## The function vectors hypothesis

The worked example is the function vectors paper (arXiv 2310.15213) from Northeastern University. The question: is there a portable component for an operation like opposite?

The intuition he builds is that the vector at the final colon token, layer after layer, accumulates more than the fact that it is a colon. By the end it knows the next token is new, and somewhere along the way it must also hold something like an instruction to apply opposite to the previous word. If that representation is roughly linear, you can run many opposite prompts, grab the vector at the last token of each, average them into one vector `h`, and add `h` to a zero-shot prompt that has no idea which game is being played.

## What NNsight adds

Running a 70-billion-parameter model several times with surgery in the middle is not an M1 MacBook job. NNsight is the interface to NDIF, a remote inference cluster made available to researchers who cannot afford to run very large models themselves (inference only, not training). It also runs models locally if you have the RAM. He mentions TransformerLens as the other popular open source option.

The design leans on Python context managers. Inside a `runner` context, each `invoker` context builds one sub-graph of reads and writes: read a layer's input, set layer 11's MLP output to zero, and so on. Nothing runs while you write it. When the outermost context exits, the whole intervention graph is sent to the cluster, the model runs with your edits, and results come back. The gotcha that follows: "we have to explicitly tell the model to save any value that we want to read outside of the context." Values you only need for computation inside the graph stay remote, which matters when each one is hundreds of thousands of numbers. Do the averaging remotely, send back only the condensed vector.

## Did it work?

The experiment has two parts in one runner. First, for layer 8 (the real study sweeps every layer and plots which ones matter), take the hidden state at sequence position -1 across a batch of opposite prompts and `.mean()` over the batch dimension, saving only the result. Second, two invokers: a clean zero-shot baseline, and a run that does `+= h` at the same layer.

The baseline mostly parrots: minimum is minimum, arrogant is arrogant, inside is inside, with the odd surprise (on gives I, answer gives yes). With `h` added, some examples tilt toward the opposite. He is upfront that the effect is modest. The paper goes further by isolating the contributions of the top attention heads instead of averaging a whole layer's output, which removes noise and makes the effect much clearer; he left that step out of the talk.

## Who should watch

Python developers who have heard of mechanistic interpretability and want to see what an intervention actually is in code, and ML engineers weighing NNsight or remote inference for research. The code snippets come from the ARENA curriculum, which he recommends as the place to learn mech interp properly.

## Related Conf42 talks

- Darya Petrashka on [building a Hugging Face agent](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent) at Conf42 Python 2024.
- Saideepak Kandibanda on [trust, explainability and regulation](https://www.conf42.com/DevOps_2026_Saideepak_Kandibanda_trust_explainability_regulation) at Conf42 DevOps 2026.
- Vasanth Mudavatu on [transparency in AI algorithms](https://www.conf42.com/Incident_Management_2025_Vasanth_Mudavatu_transparency_algorithms_ai) at Conf42 Incident Management 2025.

[Watch Boluwatife Ben-Adeola's talk](https://www.conf42.com/Python_2024_Boluwatife_BenAdeola_python_cutting_edge_language_model_research)

[Watch the talk on YouTube](https://youtu.be/uv8CnN9lcpc).

## Watch the talk

[Use of Python for Cutting edge Language Model research](https://www.conf42.com/Python_2024_Boluwatife_BenAdeola_python_cutting_edge_language_model_research) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
