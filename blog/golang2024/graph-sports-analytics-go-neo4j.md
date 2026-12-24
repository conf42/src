# Lacrosse as a graph problem, with Go and Neo4j doing the scouting

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/graph-sports-analytics-go-neo4j

In short: Rangarajan Lakshminarayanachar (Capital One) at Conf42 Golang 2024 on modelling players, plays and opponents as a Neo4j graph queried from Go

Box scores tell you who won. A graph tells you why the star player keeps fading in the playoffs. At Conf42 Golang 2024, Rangarajan Lakshminarayanachar, Senior Manager, Software Engineering at Capital One, pitches sports analytics as a graph problem: model players, coaches, games and plays as nodes and relationships in Neo4j, query them with Cypher, and drive it all from Go.

It is a lightning talk and he is upfront that it is a blueprint and a thought-provoker, not a finished product. The spark was his daughter's love of lacrosse, which he describes as a fun mix of badminton, butterfly catching and a bit of hockey.

## Why model a sports team as a graph?

He opens with Moneyball, the film that made sabermetrics mainstream, and the point that what happens on the field depends on decisions made off it. Then two cases.

Player focus: a player who excels in regular-season games but chokes in the playoffs. Coaches added training that simulated pressure. In graph form the coach, the player and the playoff games are nodes, and the analysis, the simulation drills and the actual games are the edges. "A graph says a million words," Rangarajan Lakshminarayanachar said at Conf42 Golang 2024, and the point is that a coach wants a cheat sheet, not a data dump.

Team focus: the Chicago Cubs' 2016 World Series win against Cleveland's strong pitching, where pushing pitch counts up early was part of the plan. Again, a handful of nodes and relationships capture what a spreadsheet hides.

From there he widens out: these small graphs are drops in the ocean of knowledge graphs, which he sees becoming the norm behind AI engines and analytics systems across industries.

## Why Cypher and not Gremlin?

Readability. Cypher's syntax is ASCII art for graphs: a person node, an arrow, a city node, and you can see the pattern in the query itself. Gremlin can do the job, he says, but tends to get overly complex. When the people reading the output are coaches, clarity in the query language helps the engineers too.

## What does the architecture look like?

The 10,000-foot view is cloud native. A Neo4j instance in an AWS cluster stores the graph. Go Lambdas, chosen for concurrency and performance, run the analytics modules and serve mobile and web users. The official Neo4j Go driver speaks the Bolt protocol. On scale he quotes Neo4j's own published case studies claiming it runs up to 1000x faster than SQL for greenfield systems, so file that one under vendor numbers.

## Show me the Go

The snippets are short on purpose. The model is a set of Cypher create and update statements for teams, players and the relationships between them. Connecting from Go is a few lines with the Bolt driver and basic auth, then a parameterised insert for any entity. The lacrosse model adds the sport's vocabulary as relationships: a low submarine shot, a rainbow pass, turnovers and saves.

The teaser for more advanced work is cosine similarity between nodes. A graph database lets you compare opponents, games and players against each other. In a league with 30 teams, some will play similarly, for example in relief pitching or stolen-base percentages, and finding the lookalikes helps you prepare for scenarios before they happen.

## Why does anyone pay for this?

Betting. He cites daily fantasy sports in 2014, when about 1.5 million Americans paid more than a billion dollars in tournament entry fees and FanDuel grew active customers by about 300%. Analytics is the backbone of that business, and he argues Go fits the high-concurrency side of it.

## Who should watch?

Go developers who want a first look at graph modelling with Neo4j, and anyone who has tried to answer a relationship question with five SQL joins. Do not expect benchmarks or a production system. The model and similarity query are in [rangarajl/graph-and-go](https://github.com/rangarajl/graph-and-go).

## Related Conf42 talks

- Venkateswarlu Boggavarapu on [fraud detection with graph databases](https://www.conf42.com/Machine_Learning_2025_Venkateswarlu_Boggavarapu_fraud_detection_db_graph) at Conf42 Machine Learning 2025.
- Anton Kalik on [AI with Node.js for custom sports activity](https://www.conf42.com/JavaScript_2023_Anton_Kalik_ai_nodejs_custom_sports_activity).
- Paul Marsicovetere on [combat sports principles for SRE](https://www.conf42.com/Site_Reliability_Engineering_2022_Paul_Marsicovetere_combat_sports_principles_sre).

[Watch Rangarajan Lakshminarayanachar's talk](https://www.conf42.com/Golang_2024_Rangarajan_Lakshminarayanachar_strategic_playbooks_mapped_lacrosse)

[Watch the talk on YouTube](https://youtu.be/u53vvq_kTa0).

## Watch the talk

[Graph your Game with Go: Strategic playbooks unveiled](https://www.conf42.com/Golang_2024_Rangarajan_Lakshminarayanachar_strategic_playbooks_mapped_lacrosse) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
