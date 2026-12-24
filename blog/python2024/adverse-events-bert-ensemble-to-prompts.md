# Finding adverse drug events in tweets, from BERT ensembles to prompts

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/adverse-events-bert-ensemble-to-prompts

In short: Deepak Karunanidhi (Novartis) at Conf42 Python 2024 on detecting adverse events in social posts with BERT ensembles, and why prompts may replace the training

A patient tweets that they got a headache after taking a new medicine. In pharma, that tweet may be an adverse event that has to reach the FDA, and someone has to find it among millions of posts. At Conf42 Python 2024, Deepak Karunanidhi, Associate Director of Data Science and Machine Learning at Novartis, walks through how his team built that detector with fine-tuned transformer ensembles, and argues that generative AI with prompt engineering can now skip most of the training phase.

It is a use-case talk rather than a coding one: the problem, the pipeline, the model framework, and the trade-off between fine-tuning BERT and prompting a foundation model.

## Why is this a machine learning problem at all?

Before social media, adverse events came to physicians by email or phone and were passed on to the FDA. Now pharmaceutical companies advertise new products on Twitter, Facebook, Instagram and LinkedIn, and patients report side effects in the same places. Reviewing all of it by hand is, in Deepak's words, a humongous task. The pipeline he describes pulls posts and emails through data connectors, preprocesses them, runs them through an ML platform, and sends only the flagged records to skilled technical reviewers. The junk never reaches a human.

The constraints make it harder than ordinary text classification: informal channel-specific language, anomalies that are rare (the talk frames it as perhaps one in a thousand), the need to mimic a practitioner's medical understanding, GxP compliance, and almost no tolerance for false negatives.

## Why a false positive is cheap and a false negative is not

That last constraint drives every design choice. "We should not miss any anomaly in our real data," Deepak Karunanidhi said at Conf42 Python 2024. The team accepts a skew towards false positives, since a human reviewer will clear them, and only promotes a model once it reaches around 98 to 99% recall on operational and production quality test data.

Repeatability matters too. The same text must get the same verdict on every inference, because the system sits inside a risk management framework. The talk recommends checking that the chosen framework and compute support reproducibility for safety-critical work.

## What does the anomaly identification framework look like?

- **Labelled data first.** Fine-tuning needs roughly 20,000 to 30,000 labelled records. Skilled annotators are interviewed, trained on guidelines, and work in pairs; a reviewer validates their labels, and disagreements go to a further annotator, with final labels decided by majority vote.
- **An ensemble, not a model.** Multiple BERT and BioBERT models trained with different random seeds run side by side. If any of them flags the text as an adverse event, it goes to human review.
- **A rule engine as a guardrail.** Heuristic rules based on products and medical events catch edge cases the models miss.
- **Sampling the rest.** Unflagged records are sub-sampled for business review so the team notices if the algorithm's performance degrades.
- **Pluggable models.** The framework accepts BERT today and XLM-RoBERTa, GPT or Llama 2 tomorrow, with a Chinese RoBERTa variant for Chinese text. It is built on PyTorch and Hugging Face Transformers, trained on 8 Tesla K80 GPUs in data-parallel mode, with MLflow for experiment tracking and the model registry. Hyperparameter optimisation tunes learning rate and epochs, and the best three or four models form the ensemble.

## Is BERT still worth the trouble?

Deepak is candid about the cost: long training times, a big labelled dataset, a separate PyTorch serving setup in production, a tendency to overfit on smaller datasets, and predictions that are hard to explain. His alternative is to treat a foundation model such as GPT-4, Claude or Llama 2 as a classifier, steered with in-context examples, instruction tuning and chain-of-thought prompts, and to fine-tune only if prompting cannot do the job. In his view, prompt engineering will solve the problem in most cases, which moves the team out of the model training phase entirely.

The talk does not show measured results for the prompted approach against the BERT ensemble, so treat that part as direction rather than evidence. The ensemble-plus-rules-plus-humans pattern is the transferable bit.

## Who should watch?

Data scientists in regulated industries, and anyone building a classifier where missing one positive costs far more than reviewing ten false alarms. The talk is light on code and heavy on process, which for this kind of system is where the risk lives.

## Related Conf42 talks

- Julien Simon on [Hugging Face](https://www.conf42.com/Machine_Learning_2022_Julien_Simon_hugging_face) at Conf42 Machine Learning 2022.
- Shahzeb Akhtar on [NLP's generative revolution](https://www.conf42.com/Machine_Learning_2025_Shahzeb_Akhtar_nlp_generative_revolution) at Conf42 Machine Learning 2025.
- Aditi Godbole on [prompt engineering challenges and best practices](https://www.conf42.com/Prompt_Engineering_2024_Aditi_Godbole_promptengineering_challenges_bestpractices) at Conf42 Prompt Engineering 2024.

[Watch Deepak Karunanidhi's talk](https://www.conf42.com/Python_2024_Deepak_Karunanidhi_neural_language_processingi_healthcare)

[Watch the talk on YouTube](https://youtu.be/IUsXHfDjaF0).

## Watch the talk

[The Evolution of Natural Language Processing: Leveraging Generative AI and Transformers in Healthcare](https://www.conf42.com/Python_2024_Deepak_Karunanidhi_neural_language_processingi_healthcare) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
