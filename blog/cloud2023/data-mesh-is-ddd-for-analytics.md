# A data mesh is domain-driven design for your analytics, not a product

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/data-mesh-is-ddd-for-analytics

In short: Ismael Hommani and Charles-Alban Benezech (Wescale) at Conf42 Cloud Native 2023 on data mesh as DDD for analytics, built on AWS or GCP Dataplex

If a vendor offers you a data mesh in a box, keep your wallet closed. At Conf42 Cloud Native 2023, Ismael Hommani and Charles-Alban Benezech of Wescale explain data mesh, the idea Zhamak Dehghani introduced in 2019, as domain-driven design applied to analytics: an answer to an organisational scaling problem, not a technical one. Then they sketch what a data domain could look like on AWS, and demo GCP Dataplex as one of the enablers.

The talk is built around a quote from Efrat Goldratt-Ashlag: "There is no sense in talking about the solution before we agree on the problem and no sense talking about the implementation steps before we agree on the solution." They follow it in that order.

## What problem does data mesh solve?

Hommani starts with the classic loop: users generate operational data in relational databases, an ETL pipeline moves it into a data warehouse, analysts mix it with third-party dimensions, and product owners turn the insights into features. Operational and analytical systems want different things: entities and consistency on one side, facts, dimensions and the broad picture of the business on the other.

He names two problems with the ETL bridge. First, the whole business domain gets poured into one warehouse, and keeping it coherent is hard. Second, coupling: the table schema becomes a contract with the pipeline, so a DBA cannot change a table that hundreds of pipelines read from. Data lakes fix the coupling (extract and load raw data, transform later) but tend to turn into a data swamp.

The deeper issue is Conway's law. Data engineering, DBA and data science teams are split by technology and talk through Jira tickets, so the data science team asks the data engineers for new dimensions that mean nothing to them in business terms. The central team becomes a bottleneck, people build it themselves, and you get shadow IT and several sources of truth. "So I would say that the problem is not really technical," Ismael Hommani said at Conf42 Cloud Native 2023. The tech scales; the organisation does not.

## Why domain-driven design is the key

Dehghani worked at Thoughtworks, and the speakers see no coincidence in a software design consultancy coining the term. DDD has a strategic phase (split the business domain into subdomains, agree on a ubiquitous language in a multidisciplinary team, draw bounded contexts) and a tactical one (hexagonal architecture, CQRS, event sourcing). Bounded contexts communicate through contracts such as an anti-corruption layer, an open host service and a published language, and each context has exactly one owning team, accountable for its SLAs and SLOs.

Data mesh applies the same thinking to analytics. Data domains are really data bounded contexts; the mesh's nodes are the domains and its edges are the flows between them. Inside a domain you can still run a plain ETL pipeline. On top of domain ownership come three more pillars: data as a product, a self-serve platform and federated computational governance (naming rules, API quotas, how domains talk to each other).

Their caveats are the useful part. Unlike a service mesh, you cannot install a data mesh on your cloud platform. There are enablers, but no data mesh ready solution. And if your business domain is simple, the classic ETL-centric approach is perfectly fine.

## What would it look like on AWS?

Benezech takes over for a possible implementation, and they stress the word possible. Every domain needs a catalog, a marketplace where producers publish data products with a schema, an API, a refresh frequency and the transformations to apply, so subscribers can consume them without asking the data team. Subscribers can build new products on top of existing ones, as long as that lineage is declared. An orchestrator drives the ETL stages, checks each one, updates the catalog (last refresh time, for example) and offers an admin panel for debugging stuck jobs.

His AWS sketch for one domain: catalog and orchestrator on the Serverless Framework with Lambda, API Gateway and DynamoDB; Spark on EMR for transformations; S3, Redshift or Aurora PostgreSQL as the store depending on data size and query concurrency (Redshift for large SQL workloads, Aurora when many queries run at once); and an exploration service on ECS containers rather than Lambda, because some jobs run long.

## GCP Dataplex as an enabler

Hommani closes with a GCP Dataplex demo. Dataplex is a logical layer over BigQuery, Cloud Storage, Data Catalog and IAM: a lake maps to a data domain, zones split it logically, assets (a BigQuery dataset, a storage bucket) can come from different GCP projects and arrive with technical metadata. The demo shows permissions per zone and asset, catalog search, and a business glossary with terms, relationships and a steward who owns each definition.

## Who should watch

Data engineers and architects being asked to do a data mesh, and developers who already know DDD and want to see how it maps to analytics. Light on code, strong on the why.

## Related Conf42 talks

- Agita Jaunzeme on [DataOps best practices and data mesh](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh).
- Arun Vivek Supramanian on [data mesh for AI](https://www.conf42.com/Golang_2025_Arun_Vivek_Supramanian_data_mesh_ai).
- Satish Mane and Rajeev Jaiiswal on [building an open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse) at the same event.

[Watch the talk by Ismael Hommani and Charles-Alban Benezech](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh)

[Watch the talk on YouTube](https://youtu.be/mB631adSjK4).

## Watch the talk

[What is a Data mesh for god's sake !?](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
