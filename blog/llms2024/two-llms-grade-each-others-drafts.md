# Make Claude and GPT-4 grade each other's homework

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/llms2024/two-llms-grade-each-others-drafts

In short: Chris Lele (ElevateAICoaching.com) at Conf42 LLMs 2024 on collaborative AI, where Claude 3 Opus and GPT-4 critique and rewrite each other's drafts.

One model writes, the other plays the strict teacher, then they swap. At Conf42 LLMs 2024, Chris Lele, Data Science and Machine Learning Fellow at ElevateAICoaching.com, shows a process he calls collaborative AI: Claude 3 Opus and GPT-4 score each other's drafts, feed the critiques back for a rewrite, and check each other for hallucinations. In his small experiment, one round lifted both models' educational articles to 9 and 9.5 out of 10.

## Why does educational content need this?

He comes from online learning, where the bar for factual accuracy is high. Courses are written and reviewed by subject matter experts, who know art history or upper-division calculus but are not usually trained writers, and who work against tight deadlines on huge volumes. The result is often accurate, grammatical and dry. AI writes faster, but brings hallucinations and a question of whether it can make dry material engaging while still sounding authoritative.

## Setting up a baseline

To measure improvement he needed something to improve and a way to score it. He had a model write a deliberately average 500 to 600 word chapter on large language models, modelled on mediocre online learning excerpts, after first asking it to describe what made those excerpts weak. That reflection step produced eight characteristics. His favourite sign of mediocrity: the first sentence says LLMs are a type of AI, the second starts with LLMs again, and so does the third paragraph.

Claude 3 then proposed five quality criteria: engaging language and storytelling, relatable examples, thought-provoking questions, sentence structure and clarity. Against those, the baseline chapter scored 4 out of 10. A plain one-shot prompt for the same chapter scored 7: high level, generic, typical AI. That 7 is the bar collaborative AI has to beat, otherwise the extra steps are not worth it.

## The loop

The process, as he lays it out:

1. **Pre-steps.** Each model identifies the characteristics of the original and scores it, then writes a version as close to 10 out of 10 as it can.
2. **Cross-evaluation.** Each version 1 goes to the other model to be evaluated and scored, the way a teacher would mark an essay.
3. **Rewrite.** The critique goes back to the author model, which writes version 2.
4. **Re-score.** Version 2 goes back to the other model for scoring.
5. **Hallucination check.** The other model checks version 2 for errors.

The critiques are long, which he sees as an advantage: a detailed evaluation is a very specific prompt, and LLMs do well with specificity. You could run more rounds, but he expects diminishing returns after two versions.

## Did it work?

Version 1 scored 7 for GPT-4's draft and 8 for Claude's. After one round of cross-critique, version 2 scored 9.5 for GPT-4 and 9 for Claude. Both passed the hallucination check. As the human in the loop, he agreed with the improvement and roughly with the scores, with one reservation: both drafts sometimes tried too hard to be fun and relatable, which he would fix in a third round.

Note what the baseline is. The 4 out of 10 article was model-written to imitate average human content, and the scores come from the models themselves on a single article, so read the numbers as a demonstration rather than a benchmark.

## The catch at scale

His closing thoughts are the most useful part. A 9.5 article is not the same as a 9.5 corpus. Two of the drafts opened with a variation of *imagine a world*, and 50 articles with 20 such openings would read as machine-made. His fixes: a human who knows how to steer the models, and feeding them high-quality human prose to imitate. He also suggests more variants, such as three models, or a model judging its own writing in a separate thread and comparing that with the other model's verdict.

On fact-checking he is firm: "it's always super important to have a human in the loop, especially for something like education content," Chris Lele said at Conf42 LLMs 2024. He sees the same approach working for digital marketing, PR, corporate communications and healthcare communication.

## Who should watch

Content and learning teams already using one model to draft, and anyone curious about practical LLM-as-critic loops without code. It is a short, non-technical walkthrough of one experiment.

## Related Conf42 talks

- Yelyzaveta Didenko on [how AI changed content creation for technical founders](https://www.conf42.com/Large_Language_Models_LLMs_2025_Yelyzaveta_Didenko_content_creation_founders).
- Abigail Haddad on [LLM-graded rubrics for your RAG chatbot](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot), also at Conf42 LLMs 2024.
- Venkata Sai Chaitanya Gatreddi on [LLMs in marketing strategy](https://www.conf42.com/Large_Language_Models_LLMs_2024_Venkata_Sai_Chaitanya_Gatreddi_revolutionizing_marketing_strategies).

[Watch Chris Lele's talk](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chris_Lele_collaborative_content_approach)

[Watch the talk on YouTube](https://youtu.be/3LT9pB4IB5U).

## Watch the talk

[Transforming Content Creation with Collaborative AI: A Groundbreaking Approach](https://www.conf42.com/Large_Language_Models_LLMs_2024_Chris_Lele_collaborative_content_approach) at Conf42 Large Language Models (LLMs) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
