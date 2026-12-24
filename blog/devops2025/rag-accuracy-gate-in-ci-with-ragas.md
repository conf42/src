# Gate every RAG pull request on accuracy, with Ragas in CI

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/rag-accuracy-gate-in-ci-with-ragas

In short: Nirhoshan Sivaroopan of WSO2 at Conf42 DevOps 2025 on scoring RAG retrievers and generators with Ragas metrics and failing PRs that drop below thresholds.

Unit tests tell you the code runs; they do not tell you the chatbot still answers correctly. At Conf42 DevOps 2025, Nirhoshan Sivaroopan, Software Engineer in WSO2's AI team, showed how to treat answer quality like any other regression: compute accuracy metrics for a retrieval-augmented generation feature on every pull request, and block the merge when they fall below agreed thresholds.

It is one of the more directly usable AI talks of the event, because it ends in a GitHub Actions workflow and a CSV you can actually read.

## Test the two halves separately

Nirhoshan starts with why context matters. A plain LLM answers from its pre-training, which makes answers generic and imprecise for your use case. RAG adds a retriever that searches a knowledge base for relevant documents and stuffs them into the prompt, and a generator that answers from that context. Each half fails differently, so each gets its own metrics, all from the Ragas library. The vocabulary: the question, the retrieved context, the generated answer, and the ground truth, a human-written reference answer.

## Retriever metrics: did we fetch it, and is it on top?

- **Context recall** checks whether every claim in the ground truth can be found in the retrieved context: ground-truth sentences attributable to the context divided by all ground-truth sentences.
- **Context precision** checks ranking: is the most relevant document near the top? Nirhoshan's point is practical. Hand an LLM a hundred documents with the key one buried in the middle and it may miss it and hallucinate from the wrong context.

The two pull against each other. Retrieve more documents and recall rises while precision can drop. The metrics tell you which knob to turn: the number of documents retrieved, the indexing strategy, the distance measure (cosine or Euclidean), or adding a re-ranker.

## Generator metrics: is it faithful, and does it mean the same thing?

- **Faithfulness** measures factual consistency with the context: claims in the answer that can be inferred from the context divided by all claims in the answer. Hallucinated sentences drag it down.
- **Answer semantic similarity** embeds the answer and the ground truth and compares them with cosine similarity.

These guide decisions such as which model to use and what temperature to run it at.

## The dataset is the real work

Nirhoshan is emphatic that dataset preparation is the key step. Questions must span easy, medium, hard and combined cases that resemble production; test only easy ones and you will be confident about the wrong thing. Ground truth must be written carefully, because most metrics are computed against it; sloppy ground truth makes the score meaningless.

## The pipeline

The code walks through it end to end. Run each question through the AI feature to collect answers and contexts, combine them with questions and ground truth into a dataset, evaluate with the chosen Ragas metrics, write everything to an accuracy results CSV, compute the mean per metric, and compare each against its own threshold, since each metric measures something different.

That script runs in a GitHub Actions workflow on every PR, with environment variables and secrets configured, and publishes the CSV as an artifact. Pass, and the change can merge. Fail, and you open the CSV to see which question regressed on which metric. His example: if the most relevant document is not ranked first, context precision falls, and introducing a re-ranker brings it back up.

## The costs nobody puts on the slide

He is candid about the downsides. Several metrics use an LLM as the judge, so scores vary slightly between runs and you want a highly accurate model doing the judging. Good ground truth is slow and expensive to write. LLM API costs add up at scale, and evaluation takes time in the pipeline. Budget for all three.

## Who should watch

Teams shipping RAG features into products who still review accuracy by eyeballing a few answers. If your PR checks are all green while users report wrong answers, this is the missing check.

## Related Conf42 talks

- [Ofer Mendelevitch on RAG and measuring hallucinations](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at Conf42 LLMs 2024.
- [Hilik Paz on how to evaluate your evals](https://www.conf42.com/Large_Language_Models_LLMs_2025_Hilik_Paz_evaluate_evals).
- [Abigail Haddad on automated chatbot evaluation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot).

[Watch Nirhoshan Sivaroopan's talk](https://www.conf42.com/DevOps_2025_Nirhoshan_Sivaroopan_ai_accuracy_trust)

[Watch the talk on YouTube](https://youtu.be/-c2P-9X80VY).

## Watch the talk

[Building Trust in Generative AI: Accuracy Evaluation and Automation](https://www.conf42.com/DevOps_2025_Nirhoshan_Sivaroopan_ai_accuracy_trust) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
