# A correlation heatmap hides structure that a stock network shows

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/stock-correlation-networks-with-networkx

In short: Kalyan Prasad (Creative Crewz) at Conf42 Python 2022 on turning ETF return correlations into NetworkX graphs and minimum spanning trees

A correlation matrix of 40 assets is 1,600 numbers, and a heatmap of it only tells you how close pairs are. At Conf42 Python 2022, Kalyan Prasad, Data Scientist and Analytics Manager at Creative Crewz, showed how to turn the same correlations into a network with NetworkX, prune it, and end with a minimum spanning tree where equities, bonds, commodities and currencies fall into readable clusters.

The first half is a gentle tour of graph theory; the second half is a notebook you can follow line by line.

## Why model markets as networks?

He starts with Leonhard Euler and the Königsberg bridge problem, where four land masses and seven bridges became the first nodes and edges. A network is a system of nodes connected by links, and both can carry metadata: his example is two people who connect at a conference, with age and location on the nodes and the date they met on the edge.

Finance picked this up after the 2008 crisis, when economists came to see the architecture of the financial system as central to systemic risk. Interbank networks, stock correlation networks and agent-based models followed. He also covers the three centrality measures you meet first: degree (the most connected node), closeness (the fastest communicator) and betweenness (the most influential, the one sitting on the most shortest paths).

## The warm-up: who owns Tesla and Google?

Section one uses the yfinance library to pull the institutional holders of Tesla and Google, concatenates the two DataFrames, and builds a graph with `nx.from_pandas_edgelist`, holders as sources and companies as targets. Colouring the two companies red and the holders green makes the shared owners visible at a glance. It is deliberately small, a template for exploring who holds what.

## From heatmap to graph

Section two is the real case: daily prices for 40 ETFs across 1,013 rows, from January 2013 to December 2017. Prices become daily log returns so assets can be compared, then pandas computes the pairwise correlation matrix. A seaborn clustermap shows the expected blocks, with international equity ETFs moving together and safe havens moving against equities.

His complaint about the heatmap is that it is one-dimensional: it shows how close assets are, not the shape of the whole system. So the matrix becomes an edge list and a graph of 39 nodes and 741 edges. Drawn with circular, random, spring and spectral layouts, it is a hairball.

"All these plots look pretty fancy if you observe them and they looks pretty fancy, but they actually fail to convey the information which we are actually looking from our network graph," Kalyan Prasad said at Conf42 Python 2022.

## How do you make the network readable?

Four steps, each a small function:

1. Drop weak edges: anything with absolute correlation under 0.5 goes, which removed 530 of the 741 edges.
2. Colour edges by sign, green for positive and red for negative correlation.
3. Scale edge width by correlation strength, and node size by the number of strong links, so heavily connected ETFs such as VGT and DIA stand out.
4. Switch to the Fruchterman-Reingold layout, which pulls strongly correlated nodes together, so gold sits with commodities and BND with the bond funds.

The last cluster of equities is still too dense to label, so he finishes with NetworkX's built-in minimum spanning tree. It keeps just enough edges to connect every node, and the result shows clear groups of equities, bonds, commodities and currencies.

## Who should watch

Python developers curious about graph analysis, and finance people who live in correlation matrices and want another lens. The finance theory is light; the value is the notebook, which goes from raw prices to a clean minimum spanning tree in a few dozen lines.

## Related Conf42 talks

- Venkateswarlu Boggavarapu on [graph databases for fraud detection](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph).
- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Pawel Skrzypek and Anna Warno on [ensembling for time series forecasting](https://www.conf42.com/Python_2022_Pawel_Skrzypek_Anna_Warno_ensembling_techniques_time_series_forecasting), the same event.

[Watch Kalyan Prasad's talk](https://www.conf42.com/Python_2022_Kalyan_Prasad_financial_network_analysis)

[Watch the talk on YouTube](https://youtu.be/IpggeW9dO3A).

## Watch the talk

[Financial Network Analysis using Python](https://www.conf42.com/Python_2022_Kalyan_Prasad_financial_network_analysis) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
