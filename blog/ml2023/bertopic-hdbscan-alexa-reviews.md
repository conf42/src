# BERTopic is a pipeline of swappable parts, and HDBSCAN is the clever one

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/bertopic-hdbscan-alexa-reviews

In short: Abhiram Ravikumar and Jaspal Singh Jhass (Collinson) at Conf42 Machine Learning 2023 on BERTopic topic modelling and how HDBSCAN finds clusters

Nobody can read a million product reviews, but a topic model can tell you which thousand to read. At Conf42 Machine Learning 2023, Abhiram Ravikumar, Cloud Machine Learning Engineer, and Jaspal Singh Jhass, Lead Data Scientist, both at Collinson, ran BERTopic over Amazon Alexa reviews and then took apart the clustering step inside it, HDBSCAN. The takeaway: BERTopic is modular, so every stage can be swapped when something better comes along, and HDBSCAN earns its place by not forcing every point into a cluster.

## Why topic modelling for reviews?

The framing is an Amazon Echo Dot. One review praises it for helping kids learn general knowledge and English; a tweet complains it will not work with the customer's phone and support will not pick up. Both matter, and nobody can sift hundreds of thousands of them by hand. A topic model has to cope with messy, unstructured text full of emojis and hashtags, and pull out themes worth acting on.

## What makes BERTopic a good fit?

Ravikumar walks the pipeline: embed documents with sentence transformers (or a count vectorizer), reduce dimensions with UMAP, cluster with HDBSCAN, then describe each cluster with c-TF-IDF, a class-based variant of TF-IDF that avoids centroid-based keyword extraction. The selling point is that each block is replaceable. Unhappy with UMAP, try PCA. If a better clustering algorithm shows up next year, drop it in. As he put it at Conf42 Machine Learning 2023, "new advancements in clustering can be adapted very easily."

He also explains why not k-means: it makes you choose the number of clusters, forces every point into one with no outliers, and assumes neat spherical clusters. Real review data does none of that.

## What did it find in the Alexa reviews?

The hands-on part runs in Google Colab on the Kaggle Amazon Alexa reviews dataset, using its verified reviews column. After a vectorizer config and a `fit_transform`, the biggest topic (284 reviews) is about loving Alexa and the Echo Dot, and the intertopic distance map places Hulu and streaming next to the Fire Stick. The find he highlights is a gift topic: plenty of customers bought the device for friends and family. The notebook is on GitHub.

## How does HDBSCAN find dense regions?

Jhass takes over, telling the audience to get their swimsuits ready, and starts from DBSCAN, which grows clusters by drawing a fixed-radius circle around each point. It is robust to outliers and needs no cluster count, but you have to pick the radius, and it is slow.

HDBSCAN drops the fixed radius. The core distance of a point is the distance to its k-th nearest neighbour; the mutual reachability distance between two points accounts for both of their core distances. His analogy is people in a park whose arm lengths differ: whoever you can reach is close. A minimum spanning tree over those distances links everything by the shortest paths, lifting it gives a cluster hierarchy, and pruning by a minimum cluster size condenses the tree. Clusters are then kept by a stability score that combines density and how long a cluster persists in the hierarchy. Points that belong nowhere stay as outliers.

On his benchmark chart HDBSCAN beats DBSCAN on speed as data grows, with k-means fastest but worst at clustering. For very large datasets he points to cuML's GPU-accelerated HDBSCAN. One assumption to remember: BERTopic treats every document as having one topic.

## Who should watch

Data scientists doing review mining, support ticket triage or survey analysis, and anyone who has used BERTopic as a black box. The HDBSCAN half is one of the clearer spoken explanations of the algorithm around.

## Related Conf42 talks

- Akshay Jain on [topic modelling for text](https://www.conf42.com/Machine_Learning_2024_Akshay_Jain_topic_modelling_text).
- Daniel Svonava on [vector ops for embedding-powered apps](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) at the same event.
- Sujith Samuel on [clustering system state from eBPF data](https://www.conf42.com/Site_Reliability_Engineering_2021_Sujith_Samuel_System_State_Clustering_eBPF_data).

[Watch the talk by Abhiram Ravikumar and Jaspal Singh Jhass](https://www.conf42.com/Machine_Learning_2023_Abhiram_Ravikumar_Jaspal_Singh_Jhass_data_to_discovery_clustering_bertopic_top)

[Watch the talk on YouTube](https://youtu.be/_a-mtDSpRYo).

## Watch the talk

[From Data to Discovery: Unveiling Clustering in BERTopic Topic Modeling](https://www.conf42.com/Machine_Learning_2023_Abhiram_Ravikumar_Jaspal_Singh_Jhass_data_to_discovery_clustering_bertopic_top) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
