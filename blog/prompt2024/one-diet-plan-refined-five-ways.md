# One balanced diet prompt, refined until it fits a 10-year-old's eyesight

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/one-diet-plan-refined-five-ways

In short: Reetha Vadakkekkara (Walgreens Boots Alliance) at Conf42 Prompt Engineering 2024 on refining one prompt with specifics, context, format and examples

Give me a balanced diet for a day gets you a diet for nobody in particular. Reetha Vadakkekkara, Azure Solutions Architect at Walgreens Boots Alliance, built her Conf42 Prompt Engineering 2024 talk around that one request, rewriting it step by step in ChatGPT until it described a 10-year-old boy with an eyesight problem, and showing how each change reshaped the answer.

It is a beginner-friendly talk of about 20 minutes. The single running example is its strength: you watch the same question get better, rather than read a list of tips.

## What kinds of prompts are there?

She sorts prompts into three types. Instructional prompts ask for a format or style: a poem of ten lines, an essay, a cover letter. Contextual prompts supply background, such as business growth strategies based on current economic trends. Interactive prompts treat the model as a discussion partner, asking follow-up after follow-up, the way you might talk through an election.

Her optimisation rules are four: be specific, use examples, set the context, and set the tone or level of formality. The theory is brief; the case study does the work.

## How does the answer change as the prompt sharpens?

Step one is the general prompt. ChatGPT returns a long, generic answer with an explanation of what a balanced diet is and several options for breakfast and mid-morning snacks.

Step two adds specifics: a balanced diet for a six-year-old girl. The options change to suit a child.

Step three adds context: a balanced diet for a 10-year-old boy with an issue in eyesight. The model treats eyesight as a possible nutritional question and tailors the plan.

Step four is instructional. She asks for bullet points with a maximum of ten lines, and the explanations shrink while the points stay.

Step five goes interactive. She asks what causes eyesight issues in a 10-year-old boy, in a paragraph of five sentences, and gets screen time, genetics, nutrition, bright light and UV exposure. Then she follows up with only the new question, which vitamins are needed, and the model keeps the earlier context. Reetha Vadakkekkara said at Conf42 Prompt Engineering 2024: "For the further questions, we don't need to ask the same question again, we just need to ask about what are all the vitamins required."

Finally she sets an example of the shape she wants (genetic factors as a heading with an explanation, excessive screen time as a heading with an explanation) and the model reformats the whole answer to match.

## Few-shot, chain of thought and tree of thoughts

The advanced section is brief. Few-shot learning extends the format example: the more examples you give, the better the model generalises the output you want. Chain of thought, in her framing, is asking the model to explain its reasoning step by step and then questioning that reasoning, for instance why a family history of myopia raises the child's risk, and by how much. Tree of thoughts asks for several perspectives on the response so you can pick the one to pursue. Purists will note her chain of thought leans more on follow-up questioning than on the classic worked-example prompt, but the instinct, make the model show its work, is the right one.

## Can you trust the answer?

Her evaluation section is the part to keep. No response should be taken as 100% right, because every model is limited by its training data. If the model was trained on data up to 2023, it will not know 2024 figures, so a company's latest financials need another source. She checks three things: relevance (does it answer this prompt), coherence (is it logically structured and easy to follow) and accuracy (are the facts right). Then iterate: test the same prompt in different wordings, compare the outputs, and adjust phrasing, context and examples based on what you see. A model that gives different answers to the same question in different words is telling you something.

## Who should watch

People starting with ChatGPT or Copilot at work who want to see, in one example, why detail and context matter. Experienced prompt engineers can skip it, or send it to the colleague who still types three-word prompts.

## Related Conf42 talks

- Aditi Godbole on [prompt engineering challenges and best practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices) at the same event.
- Vijay Valaboju on [prompt engineering for AI-driven learning assessments](https://www.conf42.com/Prompt_Engineering_2024_Vijay_Valaboju_learning_promptengineering_ai) at the same event.
- Dan Cleary on [prompt engineering, simplified](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified) at the same event.

[Watch Reetha Vadakkekkara's talk](https://www.conf42.com/Prompt_Engineering_2024_Reetha_Vadakkekkara_ai_interactions_performance)

[Watch the talk on YouTube](https://youtu.be/Xt-tRiOrHhk).

## Watch the talk

[Optimizing AI Interactions: Techniques in Prompt Engineering for Enhanced Model Performance](https://www.conf42.com/Prompt_Engineering_2024_Reetha_Vadakkekkara_ai_interactions_performance) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
