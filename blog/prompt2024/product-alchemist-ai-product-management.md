# Meet the product alchemist, the PM who also designs and ships with AI

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/product-alchemist-ai-product-management

In short: Sabarinath Viji Selvam (daily.dev) at Conf42 Prompt Engineering 2024 on how AI reshapes product management, from PRDs and market research to churn analysis

The churn analysis a product manager files with the analytics team and waits a week or two for can be roughed out in one ChatGPT session, if you know which segments to ask about. Sabarinath Viji Selvam, on the product management leadership team at daily.dev, argued at Conf42 Prompt Engineering 2024 that this is only the start: within three to five years one AI-assisted person will cover what a PM, designer and analyst do today, and product orgs will get 40 to 50% leaner.

Engineers will recognise the half of the talk about prompting techniques; the rest is a PM's view of where AI takes work off the plate and where it can't.

## Is product management dead?

He opens with the bold version of the claim, "product management is dead or is it?", and then softens it: the job will look very different. Sabarinath Viji Selvam said at Conf42 Prompt Engineering 2024: "We are already entering what I call the age of the product alchemist."

To get there he sorts PM work into three buckets (ideation, execution, and alignment or leading with influence) and rates AI's impact on each task, drawing on sources including Lenny's Newsletter:

- **Strategy and vision:** highly impacted, with tools such as ChatGPT, Claude, Gemini and Perplexity.
- **Specifications:** highly impacted. AI gets a PRD to perhaps 75%, and the PM polishes the last 25% before it goes to engineering. ChatPRD and WriteMyPRD are on his list.
- **User research:** moderately impacted. Feed processed interviews to a GPT and it extracts insights, but talking to customers stays human.
- **Roadmaps:** AI drafts an outline; the final version still comes out of sessions with design and engineering.
- **QA:** highly impacted, as AI-driven testing tools improve.
- **Stakeholder alignment:** moderate at most. Convincing people and building a case for a product remain people work.

## What happens to the org chart?

Today's trifecta of engineer, designer and PM (plus an analyst) collapses into a hands-on product alchemist who generates wireframes and mockups, writes code and launches. He also expects the group PM layer to flatten while senior individual contributors grow in importance. His sketch takes a 12-person product org with a VP, directors, senior PMs and junior PMs, and claims at least a 40 to 50% reduction in typical team size because the tools free up so much time. It's a prediction, not a measurement, and he presents it as one.

## Which prompting techniques does a PM need?

The toolkit is the standard one, well explained: assign a persona (imagine you are Christopher Nolan and pitch me a storyline), zero-shot, few-shot, meta prompting with explicit rules, and chain-of-thought. His few-shot example feeds a GPT pairs of client brief and content so it matches tone and brand guidelines on the next brief. The chain-of-thought example is the classic: asked how many apples a cafeteria has after starting with 23, using 20 and buying 6, the model says 27; shown one worked example step by step, it gets 9.

## What do the demos show?

Two case studies, both in ChatGPT.

**Market research for a sports management app.** Told to act as a market researcher, the model estimates TAM, describes the market's growth and lists segments such as amateur sports clubs and educational institutions. Asked for features for amateur clubs, it proposes member management, events and scheduling, notifications and rosters. Then he asks it to prioritise with ICE (impact, confidence, effort) or MoSCoW. The model fills in scores, and he's clear that this is where the PM's real work begins: talk to users, judge the business impact, then feed that back in.

**Churn analysis.** He uploads a public churn dataset of a fictitious finance company (credit score, demographics, balance, tenure, card ownership, activity, salary). ChatGPT lays out an approach, categorises the fields, builds a correlation matrix and finds satisfaction score negatively correlated with leaving. It ignores age and salary until he asks, then reports that older customers churn slightly more, with little difference by salary. Without AI, he says, that analysis request might take a few days to a week or two in an analytics backlog. With it, the PM does the preliminary pass and hands the analysts something to build on. The lesson in the demo: you still need to know which segments matter, because the model didn't think of age on its own.

## Who should watch

Product managers and engineering leads curious how far ChatGPT gets in PM work today, and anyone hiring for product roles. Engineers already fluent in prompting can skip the techniques section and jump to the demos.

## Related Conf42 talks

- Adhikar Babu on [a product manager's take on AI-fication in fintech](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification) at Conf42 Machine Learning 2024.
- Dan Cleary on [prompt engineering simplified](https://www.conf42.com/Prompt_Engineering_2024_Dan_Cleary_promptengineering_ai_simplified) at Conf42 Prompt Engineering 2024.
- Aditi Godbole on [prompt engineering challenges and best practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices) at Conf42 Prompt Engineering 2024.

[Watch Sabarinath Viji Selvam's talk](https://www.conf42.com/Prompt_Engineering_2024_Sabarinath_Viji_Selvam_productmanagement_ai_solutions)

[Watch the talk on YouTube](https://youtu.be/l7m9cLt5v2w).

## Watch the talk

[AI-Powered Digital Product Management: The Smart Shortcut from Idea to Market-Ready Solution](https://www.conf42.com/Prompt_Engineering_2024_Sabarinath_Viji_Selvam_productmanagement_ai_solutions) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
