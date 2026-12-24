# Catching the grant application that came back with a few words changed

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/catching-resubmitted-grant-applications-nlp

In short: Akshay Jain (Innovate) at Conf42 Machine Learning 2024 on spaCy, TF-IDF similarity and clustering to triage funding applications

Reject a funding application and some applicants will reword a few paragraphs and send it straight back. Akshay Jain, Data Engineering Manager at Innovate, a government funder that backs companies' projects, used his [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Akshay_Jain_topic_modelling_text) talk to show how his team triages a flood of long-form applications with classic NLP: spaCy for named entities, TF-IDF style similarity to spot near-duplicates, and clustering to map which sectors the money is flowing into.

It is a practitioner's progress report on a real pipeline, part shipped and part still in the lab, and it uses plain Python libraries rather than large language models.

## What is the team actually trying to find?

Four things, in his framing:

- **Entities.** Which people, organisations and countries appear in an application, so public money doesn't go to a sanctioned company or person.
- **Similarity.** Whether two applications are near-copies, either resubmissions after a rejection or the same bid sent to several categories.
- **Sectors.** Which industry each application really belongs to, to read market trends and plan reviewer capacity.
- **Hierarchy.** Which sub-categories under each industry attract the most applications and funding.

## How much code does entity extraction take?

Very little, which is his point. Load a spaCy model (he demos en_core_web_lg), pass in text, and read back the entities. His sample is a news extract about Andy Murray's 500th hard-court win in Dubai: spaCy tags the players as people, Dubai as a location, the Qatar Open as an event, plus dates and cardinal numbers. Built-in types cover persons, organisations, geopolitical entities, products, laws, dates and more. Store the output and you have a queryable index for compliance checks.

## How do you catch a lightly edited resubmission?

Two routes. The quick one uses a library's built-in document similarity, which handles tokenisation and lemmatisation internally and returns a score; his toy example compares a sentence about salty fries and hamburgers with one about fast food tasting good. Above a threshold, the pair is flagged, and if an earlier rejected application resembles a new one, the new one gets a closer look.

For anything more custom (TF-IDF, n-grams, cosine similarity over vectors) the text needs cleaning first: lowercasing, stripping punctuation and stop words, tokenising and lemmatising so related word forms land on the same root. NLTK does most of that.

## Which clustering worked?

They started with k-means on vectorised text, which separated applications into sector clusters well enough. Fuzzy c-means did better on their data, which he puts down to how the words in these applications connect in vector space. That matters because a company registered in one sector often applies for innovation in another, and soft cluster membership captures that overlap. On top of the clusters they extract the most frequent bigrams and trigrams to label what each cluster is about. The pipelines run in Python on AWS, using SageMaker notebooks.

## What isn't solved yet?

The topic hierarchy. They are experimenting with agglomerative clustering to build a tree from category down to sub-topics and tags, and he is candid about it. "Right now, the results which we are seeing on this particular technique using algorithm clustering is not that much satisfactory," Akshay Jain said at Conf42 Machine Learning 2024.

One more finding runs against fashion: they tried keyword-extraction libraries, which gave reasonable results, but for their domain the basic Python approach of n-grams plus term frequency and inverse document frequency gave better ones.

## Who should watch

Engineers facing a pile of long, similar documents (grants, tenders, claims, support tickets) who want a cheap, explainable baseline before reaching for embeddings or an LLM. The talk's own abstract is about streaming data pipelines and doesn't describe it, so go by this summary instead. Researchers looking for new topic modelling methods can skip it.

## Related Conf42 talks

- Abhiram Ravikumar and Jaspal Singh Jhass on [clustering and BERTopic](https://www.conf42.com/Machine_Learning_2023_Abhiram_Ravikumar_Jaspal_Singh_Jhass_data_to_discovery_clustering_bertopic_top) at Conf42 Machine Learning 2023.
- Mohit Mittal on [NLP text processing and analytics](https://www.conf42.com/Cloud_Native_2025_Mohit_Mittal_nlp_text_processing_analytics) at Conf42 Cloud Native 2025.
- Shahzeb Akhtar on [NLP's generative revolution](https://www.conf42.com/Machine_Learning_2025_Shahzeb_Akhtar_nlp_generative_revolution) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/cypbZZdsX0E).

## Watch the talk

[Topic modelling for text documents using NLP techniques](https://www.conf42.com/Machine_Learning_2024_Akshay_Jain_topic_modelling_text) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
