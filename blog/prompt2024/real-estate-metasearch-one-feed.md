# One flat, five listings, three square footages, and the ML that merges them

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/real-estate-metasearch-one-feed

In short: Kirill Mozheykin (Kalinka Group) at Conf42 Prompt Engineering 2024 on how ML-driven metasearch merges, dedupes and ranks real estate listings

Anyone who has hunted for a flat knows the routine: the same property on three sites, with three prices and two different ideas of how big the kitchen is. Kirill Mozheykin, a private broker and former Chief Product Officer at Kalinka Group, gave Conf42 Prompt Engineering 2024 a guided tour of real estate metasearch: the machine learning that pulls listings from many platforms into one feed, merges the duplicates, fills the gaps and ranks what's left.

It's an industry overview rather than a build log. There's no architecture of his own on show; instead he maps the problems, the standard techniques and the companies using them, which makes it a useful orientation for engineers about to work on property or marketplace search.

## Why is property search so messy?

Kirill Mozheykin said at Conf42 Prompt Engineering 2024 that across platforms like Zillow, Redfin and Realtor, "Listings are inconsistent, data isn't standardized, and you often find yourself jumping between sites". He breaks that into three problems:

- **A fragmented market.** Listings are spread over many platforms, so buyers and sellers miss opportunities unless they check every source.
- **Inconsistent data structures.** One site lists square footage, another highlights amenities; formats and terminology differ, so comparing is hard.
- **Weak personalisation.** Users get bombarded with irrelevant listings or miss good matches.

Metasearch answers by aggregating from MLS databases and brokerage websites, normalising terms and formats, removing duplicates and presenting one list. His flagship example is Flatfy, which aggregates listings from more than 10,000 websites in 30 countries and uses machine learning to filter duplicates, fill in missing details such as addresses and prices, predict prices for thin listings, and run convolutional neural networks over photos to spot watermarks and judge renovation quality.

## What makes metasearch hard to build?

Four engineering challenges, in his order:

1. **Data collection.** Most real estate sites impose strict API limits, so real-time access is hard and listings go stale, which costs user trust. Integration then means normalising formats and terminology, and deduplicating postings made several times by users or agencies, which matters for SEO as well as for users.
2. **Recommendations.** Collaborative filtering learns from clicks, previous searches and interactions; content-based filtering matches preferences against price, size, location and amenities. Platforms use both.
3. **Images.** CNNs detect interior styles, kitchens, layouts and swimming pools, so users can search by what a place looks like; image deduplication removes repeated photos within a listing.
4. **Scale.** Distributed search engines such as Elasticsearch or Apache Solr handle indexing and real-time queries over large volumes.

## How does the ranking work?

The search layer is classic information retrieval plus language models. BM25 ranks listings against a query using term frequency and document length; vector space models represent listings and queries as vectors to measure similarity. BERT-style models handle intent and jargon, for instance whether condo and apartment mean the same thing in a given context, and let users describe what they want in natural language rather than keywords.

On top of that he lists the ML jobs that keep the feed clean: matching duplicates across sites by pattern recognition and key identifiers, predicting missing values from similar listings, normalising location names, and spotting fraudulent listings as anomalies. Automated valuation models combine price history, location and image data; he cites error margins as low as 4% for homes and 6% for commercial properties.

## Who is doing this already?

The case studies cover Zillow (its Zestimate draws on millions of property photos and data points), Trulia (recommendations from browsing behaviour), Redfin (personalised recommendations and real-time market data), CBRE (predictive analytics for commercial investment and ML-backed virtual tours) and Itransition (ML systems that gather data from public databases and social media). On the agent side, Lofty, an AI-powered real estate CRM, automates follow-ups, while chatbots provide round-the-clock answers and tools such as VEED.IO help produce video tours.

## Who should watch

Engineers and product managers starting on marketplace or listings search, in property or any domain where the same item shows up in many feeds with different data. If you already run entity resolution and learning-to-rank in production, the talk's breadth will be familiar; its value is the map of the domain and its players.

## Related Conf42 talks

- Sergey Polyashov on [ML-powered search and recommendation, from core concepts to scalable systems](https://www.conf42.com/Machine_Learning_2025_Sergey_Polyashov_recommendation_search_scalable) at Conf42 Machine Learning 2025.
- Laura Ham on [building a search application with the Weaviate vector search engine](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) at Conf42 Machine Learning 2022.
- Olanrewaju Oyedele on [AI-powered personalisation](https://www.conf42.com/Prompt_Engineering_2024_Olanrewaju_Oyedele_personalization_ai_userexperience) at Conf42 Prompt Engineering 2024.

[Watch Kirill Mozheykin's talk](https://www.conf42.com/Prompt_Engineering_2024_Kirill_Mozheykin_metasearch_realestate_property)

[Watch the talk on YouTube](https://youtu.be/Kyrcuzm7zQw).

## Watch the talk

[Meta-Search in Real Estate: Streamlining Property Search Across Multiple Platforms with Machine Learning](https://www.conf42.com/Prompt_Engineering_2024_Kirill_Mozheykin_metasearch_realestate_property) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
