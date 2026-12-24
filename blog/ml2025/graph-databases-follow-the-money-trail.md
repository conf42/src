# Fraud rings hide in joins; graph databases follow the money

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/graph-databases-follow-the-money-trail

In short: Venkateswarlu Boggavarapu (JPMorganChase) at Conf42 Machine Learning 2025 on graph algorithms, GNNs and embeddings for financial fraud detection.

A money laundering ring is a graph problem pretending to be a table. At Conf42 Machine Learning 2025, [Venkateswarlu Boggavarapu](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph), Vice President and Senior Lead Data Engineer at JPMorganChase, explains why fraud detection gets easier once accounts, customers, devices and transactions are nodes and edges, and walks from classic graph algorithms to graph neural networks.

It's a broad, well-structured survey with 16 years of database and cloud experience behind it. If you have never run PageRank on anything but a homework assignment, this is a good map of the territory.

## Relational databases make you pay per hop

The core argument: fraudsters exploit relationships. Shell companies, fake identities, mule accounts. Tracing those through a relational schema means join after join, and deep connections get slow and expensive on large data sets. A graph database stores the relationships directly, so following a money trail five hops out is the normal case instead of the query that times out.

In his model, nodes are checking and savings accounts, customers, transactions, merchants, devices and IP addresses. A device used to access several unrelated accounts is suddenly visible as a single node with too many edges.

## Three algorithm families do the heavy lifting

Venkateswarlu groups the useful algorithms into three families:

- **Community detection** finds clusters that trade heavily among themselves and barely touch anyone else. Several accounts moving funds rapidly in a closed loop is the textbook pattern for collusion.
- **Centrality** ranks nodes by importance. Betweenness centrality flags nodes that sit on many shortest paths, which is exactly where a money mule lives. Degree centrality flags hubs, which could be a busy legitimate business or a fraud hub, so context matters.
- **Pathfinding** traces how funds move between two accounts. Short paths suggest direct transfers; long, convoluted ones suggest layering.

## Graph features make ordinary models smarter

You don't have to throw away your existing fraud models. Network metrics such as degree and PageRank, path lengths, repeated path patterns, timing of fund flows, and community size and density all become features for conventional classifiers. He cites improvements of up to 35% in detection accuracy in some cases when graph-based features are added.

Then come graph neural networks, which skip the hand-crafted features entirely. The intuition he gives for message passing is that each node is a little messenger, combining what its neighbours tell it with what it knows and passing it on. GNNs handle node classification (is this account fraudulent?) and graph classification (is this whole network?). For teams that still want familiar tools, graph embeddings such as Node2Vec, graph autoencoders, TransE and GraphSAGE turn nodes into vectors for clustering and classification. GraphSAGE gets a special mention because it can embed nodes it hasn't seen yet, which matters when new accounts appear every second.

## A case study and the unglamorous parts

The case study is a laundering operation hidden across seemingly unrelated accounts linked by over 200 structured transactions. Temporal analysis exposed the layering, and the investigation led to the recovery of $4.7 million and the identification of a previously unknown criminal network.

The implementation advice is refreshingly practical. Data integration needs ETL pipelines and entity resolution, so that "John Smith" and "J Smith" become one node. Scale needs indexing, caching, sharding and distributed processing, with streaming for real-time detection and batch for deeper analysis. Privacy rules such as GDPR and CCPA call for granular access controls and anonymization. Start with a pilot on one use case, train your analysts, and integrate with the fraud tools you already run rather than replacing them.

## Who should watch

Data engineers and fraud analysts at financial institutions who are weighing a graph database, and ML engineers curious where GNNs actually earn their keep. It's conceptual rather than hands-on: no query language or vendor demo.

## Related Conf42 talks

- [Pushap Goyal on distributed graph technology with Spanner Graph](https://www.conf42.com/Incident_Management_2025_Pushap_Goyal_graph_spanner_security) uses graphs to speed up incident response.
- [Vinod Upputuri on AI-powered fraud detection](https://www.conf42.com/DevOps_2025_Vinod_Upputuri_ai_fraud_machine) covers the machine learning side of the same fight.
- [Vijaya Kumar Guntumadugu on cloud-based anti-money laundering](https://www.conf42.com/Large_Language_Models_LLMs_2025_Vijaya_Kumar_Guntumadugu_banking_compliance_money) shows where AML compliance meets AI.

[Watch Venkateswarlu Boggavarapu's talk](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/n-yC39Mbe_4).

## Watch the talk

[Advancing Financial Fraud Detection with Graph Databases: Innovations and Applications](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
