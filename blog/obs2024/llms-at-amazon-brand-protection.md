# An LLM primer that ends in Amazon's 2-billion-document counterfeit hunt

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/obs2024/llms-at-amazon-brand-protection

In short: Satyanand Kale and Gayathri Shivaraj (Amazon) at Conf42 Observability 2024 on using LLMs, RAG and cheap hosting tricks to cut infringement audits by 80%

Most LLM 101 talks stop at the transformer diagram. At Conf42 Observability 2024, Satyanand Kale, Senior Software Development Engineer in Amazon's brand protection organisation, and Gayathri Shivaraj, Senior Program Manager at Amazon, go from attention heads all the way to the bill: what it costs to run models and a retrieval index at Amazon scale, and how his team uses LLMs to cut human audits for infringement detection by 80% for famous brands.

It is a broad primer first and a case study second. If you already know what self-attention is, skip ahead to the hosting, RAG and cost sections, which are where the talk earns its slot.

## What ground does the primer cover?

Gayathri opens with the basics: LLMs as models trained on huge datasets to understand and generate language, built from three pieces (the transformer architecture, pre-trained parameters, fine-tuning), and good at generation, translation, summarisation, sentiment analysis, classification and named entity recognition. Satya then walks the transformer from the 2017 "Attention Is All You Need" paper by Vaswani et al.: self-attention, positional encoding, feed-forward layers, encoder and decoder, multi-head attention, layer normalisation and residual connections. His example is the classic one, where "cat" in "the cat sat on the mat" pays most attention to "sat" and "mat".

On fine-tuning he lists three approaches: hyperparameter tuning (learning rate, batch size, epochs), one- or few-shot learning in the prompt, and domain adaptation for a single well-defined task.

## Playground, managed endpoint or your own box?

The practical middle section is a ladder of hosting options. At the bottom: playgrounds and APIs, with AWS Bedrock (Jurassic-2, Titan, Claude, Command, Llama, Mistral, Stable Diffusion, plus embedding models) and a live tour of the Hugging Face hub with Mistral 7B Instruct. The free serverless inference there is throttled per API key, which is why he warns it is for experiments only. Next rung: Hugging Face dedicated endpoints billed by the hour, or deploying the same model into your own SageMaker account with the code Hugging Face generates. Top rung: fine-tuned models on Bedrock, Bedrock's Custom Model Import (Mistral, Flan and Llama architectures at the time), or your own inference code and model tarball on a SageMaker endpoint.

## RAG, and what the index really costs

The limitations list is the familiar one: hallucinations, a training cut-off, weak domain knowledge, bias, expensive fine-tuning and sensitive data. Their fix for the first three is retrieval-augmented generation in four steps: pick a knowledge base, clean and index it (AWS OpenSearch, a vector database on the FAISS engine, Pinecone), build a fast retrieval layer (k-NN, semantic or keyword search), then stitch the results into the prompt.

Then come the numbers. An ml.g5.12xlarge with four NVIDIA A10G GPUs runs about $7 an hour; an ml.p4d.24xlarge with eight A100s about $37. And the retrieval side is no cheaper: Satya's team keeps an infringement knowledge base of "2 billion documents that costs us around million dollars a year", he said at Conf42 Observability 2024. His advice is to index with IVF-Flat or IVF-PQ rather than HNSW to cut memory, and to treat the index as a cost line in its own right.

The cost playbook beyond that: per-request APIs when you don't need a fine-tuned model, distillation, quantisation from FP32 to FP16, pruning, autoscaling, async invocation and batching, reserved and spot instances, response caching, and model cascading, where a small cheap model filters traffic and only the hard cases reach the big one.

## How does Amazon brand protection use it?

The case study is short but concrete. The team detects trademark and copyright violations by analysing brand names, logos and other IP on product listings against a corpus covering trademarks for around 100,000 brands and copyrights and logos for another 50,000. LLMs also spot counterfeits through subtle listing differences, catch obfuscations such as N1ke for Nike, and help analyse seller behaviour.

The headline figures: "we reduce the human audits for detecting infringements by 80% for famous brands like Apple", Satya said at Conf42 Observability 2024. For hard-to-find copyright violations the LLM runs on around 1 million products a day and flags about 20% of them, around 200,000, for a deeper look. He also points to public Amazon features built on LLMs: review highlights, generated listing content for sellers and Amazon Pharmacy answering questions from internal wikis.

## Who should watch

Engineers who need a single map of the LLM stack on AWS, from playground to self-hosted endpoint, and anyone pricing a RAG system who has only priced the model. Practitioners deep in LLM ops will find the first half familiar.

## Related Conf42 talks

- Samuel Baruffi on [RAG on AWS](https://www.conf42.com/Large_Language_Models_LLMs_2024_Samuel_Baruffi_aws_empowered_rag) at Conf42 Large Language Models 2024.
- Suraj Muraleedharan on [operating Amazon Bedrock workloads](https://www.conf42.com/Large_Language_Models_LLMs_2024_Suraj_Muraleedharan_amazon_bedrock_operational).
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations).

[Watch Satyanand Kale and Gayathri Shivaraj's talk](https://www.conf42.com/Observability_2024_Satyanand_Kale_Gayathri_Shivaraj_leveraging_large_language)

[Watch the talk on YouTube](https://youtu.be/JiU525Fy1Fg).

## Watch the talk

[Leveraging Large Language Models for Advanced AI Applications: A Comprehensive Guide](https://www.conf42.com/Observability_2024_Satyanand_Kale_Gayathri_Shivaraj_leveraging_large_language) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
