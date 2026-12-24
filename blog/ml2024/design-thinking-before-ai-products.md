# Stop being a hammer looking for generative AI nails

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/design-thinking-before-ai-products

In short: Arushi Srivastava (NTT Data) at Conf42 Machine Learning 2024 on bolting AI checks onto Stanford's five design thinking modes before you build

Most AI products that flop are technically fine and solve nobody's problem. At Conf42 Machine Learning 2024, Arushi Srivastava, Senior Director at NTT Data, argued that the trust and adoption problems haunting AI apps are largely design problems, and showed how to take the five-mode Stanford d.school design thinking process and add AI-specific checks to each step instead of learning a whole new framework.

Srivastava has 20 years in software consulting, from Java EE through big data, IoT and blockchain to AI, and now leads designers, developers and architects shipping AI for enterprise customers. This is a process talk with no code, and it knows it.

## Why don't users trust AI products?

She lists the usual suspects: bias, accuracy that decays as data drifts, explainability, security plus copyright and IP, quality (parroting, outdated answers) and hallucinations. Her favourite example of the last one, heard on NPR, is a product review writer where an AI asked about gym belts drifted into waist belts and fashion belts.

The root cause she names is tunnel vision. Teams built the algorithm first and thought about the end user later. She adds that data is now a fourth participant next to people, process and technology, and nobody designs from its point of view. And it is all new: nobody has lived in an AI world before, so nobody knows what to expect from it, users included.

Design thinking doesn't fix the talent gap or the energy bill of large models, she concedes. It goes after the adoption and trust part: the user at the centre, cross-functional teams to catch bias, and iterations that get the thing back in front of users early.

## When is design thinking the wrong tool?

This is the most useful section, because it saves you from the workshop nobody needed. It is not a band-aid for a production trust crisis you need fixed within a week. It is not a quick response to a competitor. And it is not for teams who have the technology and are shopping for a problem. "So there again, hammer looking for nails," Arushi Srivastava said at Conf42 Machine Learning 2024, about the enterprise rush to put generative AI into insurance and everything else. Use it when you have a user group, a wicked problem with no obvious answer and a new experience to create.

Her running example is AI-recommended treatment plans from electronic health records. Done through design thinking, the first finding may be that patients shouldn't be the user group at all. Physicians or nurse practitioners might be, with different recommendations per role and a confidence score that tells a doctor how much weight to give the output.

## What changes in each mode for AI?

Rather than adopt IBM's Design for AI framework (shown as the alternative, with a steeper learning curve), she keeps the five Stanford modes and adds AI considerations:

- **Empathize**: observe users in the non-AI world, in context. Sit with the patient when the diagnosis lands, not on a video call. Pick data sources for authenticity and accuracy, and fit general-purpose AI to the user's context.
- **Define**: write the problem statement and the how-might-we questions, then pull in security, privacy, infrastructure and technology teams for the non-functional side. Write down the values each phase is tested against: target accuracy, acceptable drift, the continuous learning approach, privacy guidelines.
- **Ideate**: seek out alternative and even conflicting data and points of view, which she argues makes models less biased and harder to manipulate. List the AI pitfalls, and borrow from parallel universes: a healthcare team looks at retail and finance.
- **Prototype**: prototypes need more technology than wireframes now. Set test goals from the values in the define mode, split the problem into modules and test each, and expect users to colour outside the lines.
- **Test**: show something users can actually poke, not a verbal idea, record their reactions and keep asking why, even if the answer is a pivot.

## Who should watch

Product managers and tech leads about to start an AI product, and engineers who keep being handed "add GenAI to it" tickets. If you already run discovery with real users, the AI-specific checklist in the define and prototype modes is the part to steal.

## Related Conf42 talks

- Pramod Nammi on [AI product management for enterprises](https://www.conf42.com/Machine_Learning_2024_Pramod_Nammi_unleashing_innovation_mastering) at Conf42 Machine Learning 2024.
- Adhikar Babu on [a product manager's take on AI-fication in fintech](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification), same event.
- Saideepak Kandibanda on [trust, explainability and regulation](https://www.conf42.com/DevOps_2026_Saideepak_Kandibanda_trust_explainability_regulation) at Conf42 DevOps 2026.

[Watch Arushi Srivastava's talk](https://www.conf42.com/Machine_Learning_2024_Arushi_Srivastava_design_think_create)

[Watch the talk on YouTube](https://youtu.be/s_kvQcr1aNI).

## Watch the talk

[Design Think before you create your next AI product](https://www.conf42.com/Machine_Learning_2024_Arushi_Srivastava_design_think_create) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
