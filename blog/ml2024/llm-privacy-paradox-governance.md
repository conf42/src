# The data that makes an LLM capable is the data that makes it leak

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/llm-privacy-paradox-governance

In short: Pratik Thantharate (Paycor) at Conf42 Machine Learning 2024 on the LLM privacy paradox and why governance plus DevSecOps has to share the fix

The indiscriminate scraping that gives large language models their range is the same thing that lets them repeat a credit card number or a private message word for word. Pratik Thantharate, Principal Software Engineer in Test at Paycor, frames that tension as a privacy paradox in his [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry) talk, and argues there is no purely technical way out: it takes technique, DevSecOps practice and governance together, plus accepting some trade-offs.

Set expectations: this is a short position talk, a structured argument rather than a demo. There's no code, no benchmark and no case study, which makes it a quick listen for leads and policy-minded engineers and a skip for anyone wanting implementation detail.

## What exactly is the paradox?

Training an LLM means ingesting a mind-boggling amount of web pages, books and personal communication with little filtering. That lets the model memorise and regurgitate sensitive material verbatim: credit card numbers, private messages, copyrighted text, defamatory content. And the harm doesn't stop at leaks. The same data carries societal biases, stereotypes and misinformation, which the model absorbs and spreads at scale.

So the data driving the capabilities is also the source of the privacy and human rights risk. Constrain training data too hard and you undermine the model's broad knowledge; leave ingestion unchecked and the risk is unacceptable.

## Can't we just filter the data?

Partly. Thantharate lists data filtering, differential privacy and synthetic data as the main technical mitigations, and is realistic about them: at the scale of modern language models they are computationally and logistically hard to apply. "We may also need to accept that some calculated privacy trade offs are unavoidable, at least with this current method," Pratik Thantharate said at Conf42 Machine Learning 2024. His answer is a governance framework that assesses and manages risk per use case, rather than one rule for every deployment.

## Why can't we audit what a model learned?

Because even with cleaner training data, an LLM is an opaque black box. Its complexity makes it impossible to trace which data influenced a given output, and without that you can't show the system is safe and unbiased or hold anyone accountable when it goes wrong. Monitoring and better visibility into model behaviour help, but his argument is that transparency and auditability have to be designed in from the ground up, not bolted on after release.

## Where does DevSecOps come in?

This is his practical anchor. Treat privacy and ethical AI principles the way DevSecOps treats security: integrated into every phase of the development cycle for LLM systems, owned by cross-functional teams rather than a review at the end. Alongside that, he calls for continued research into privacy-preserving training and secure ML techniques, and for governance frameworks built jointly by companies, policymakers and representatives of the communities the models affect.

## Who should watch

Engineering managers, QA and security engineers starting to own LLM features, who need a concise vocabulary for the privacy risks to bring to a design review. Practitioners already doing differential privacy or red-teaming won't learn new methods here; the related talks below go deeper.

## Related Conf42 talks

- Eugene Neelou's [gentle introduction to LLM security](https://www.conf42.com/Large_Language_Models_LLMs_2024_Eugene_Neelou_gentle_introduction_llm_security) at Conf42 Large Language Models 2024.
- SantoshKumar Pulijala on [ethics and privacy of AI in educational technology](https://www.conf42.com/Prompt_Engineering_2024_SantoshKumar_Pulijala_ethical_challenges_privacy) at Conf42 Prompt Engineering 2024.
- Arun Vivek Supramanian on [ethical data engineering, privacy and bias](https://www.conf42.com/Machine_Learning_2025_Arun_Vivek_Supramanian_privacy_engineering_ethical) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/Q4oxGUg4Fco).

## Watch the talk

[The Privacy Predicament: Averting the Perils of Data-Hungry Language Models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
