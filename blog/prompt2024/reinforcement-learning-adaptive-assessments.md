# Treat the learner as the state and the next question as the action

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/reinforcement-learning-adaptive-assessments

In short: Vijay Valaboju (Microsoft) at Conf42 Prompt Engineering 2024 on reinforcement learning for adaptive assessments, learning paths and gamified feedback.

A fixed exam measures what you knew on the day; an adaptive one decides what to ask next. At Conf42 Prompt Engineering 2024, [Vijay Valaboju](https://www.conf42.com/Prompt_Engineering_2024_Vijay_Valaboju_learning_promptengineering_ai), senior software engineer at Microsoft, framed AI-driven assessment as a reinforcement learning problem: the learner's knowledge is the state, the system's choice of content or question is the action, and performance feedback is the reward.

It's a short conceptual talk. Despite the title, prompt engineering barely appears; what you get is a clean map of where RL fits in a learning platform.

## How does the RL framing work?

He starts from the textbook definition: RL is "a branch of machine learning focused on how agents should take actions in an environment to maximize cumulative rewards through trial and error method," Vijay Valaboju said at Conf42 Prompt Engineering 2024. Map that onto education and the agent is the learner or the adaptive system, the environment is the content and assessments, the state is the learner's knowledge level, actions are the choices the agent makes, and rewards are feedback on performance.

Once you see it that way, most of the features of a modern learning product fall out as policies.

## What does an adaptive system change?

- **The curriculum.** Performance is analysed in real time, so a learner who excels at maths gets advanced topics now, without the usual waiting period.
- **The difficulty.** Accuracy and response time decide how hard the next challenge is, high enough to teach and low enough to avoid frustration. His example is a software developer preparing for a cloud computing certification, getting targeted questions on their weak spots.
- **The feedback.** Instead of a score at the end, the system explains mistakes and misconceptions immediately, then adjusts the path: new content where the learner is ready, foundations revisited where not.
- **The rewards.** Badges, points or virtual currency tuned to the individual, with achievements set at the learner's skill level so they stay challenged but not overwhelmed. A language platform that sees heavy engagement with speaking exercises can incentivise writing tasks to balance the two skills.

He also covers continuity across laptop, phone and watch, and anytime-anywhere assessments for working professionals and remote learners.

## Can it plan ahead?

That's the most ambitious section. Using historical data and industry trends, an RL system could predict which skills a learner will need, introduce those topics early, and optimise the long-term trajectory by modelling how skills interact, so the path builds competence rather than a pile of badges.

## What's still hard?

He names two challenges: algorithmic bias, which matters for fairness and transparency in educational technology, and the sheer complexity of human learning. Future work, in his view, is better interpretability and combining RL with NLP.

## Who should watch

Product people and engineers in edtech or internal training platforms who want a vocabulary for adaptive learning. If you already build RL systems, there's no reward design, algorithm or result here to dig into; it's an overview.

## Related Conf42 talks

- Vijay Kumar Valaboju gave a related talk on [reinforcement learning assessments](https://www.conf42.com/DevSecOps_2024_Vijay_Kumar_Valaboju_reinforcement_learning_assessments) at Conf42 DevSecOps 2024.
- [SantoshKumar Pulijala](https://www.conf42.com/Prompt_Engineering_2024_SantoshKumar_Pulijala_ethical_challenges_privacy) of HCL Global Systems on ethics and privacy in educational AI, from the same event.
- [Olanrewaju Oyedele](https://www.conf42.com/Prompt_Engineering_2024_Olanrewaju_Oyedele_personalization_ai_userexperience) of Codeweavers on AI personalisation and user experience.

[Watch the talk on YouTube](https://youtu.be/PrPZZYU-eOA).

## Watch the talk

[Prompt Engineering in Reinforcement Learning: AI-Driven Assessments for Continuous Learning and Skill Development](https://www.conf42.com/Prompt_Engineering_2024_Vijay_Valaboju_learning_promptengineering_ai) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
