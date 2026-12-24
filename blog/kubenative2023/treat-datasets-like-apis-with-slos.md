# Your tables are APIs, so give them contracts and SLOs

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/treat-datasets-like-apis-with-slos

In short: Antoni Ivanov (VMware) at Conf42 Kube Native 2023 on APIs for data, data SLOs and running the DevOps cycle on pipelines with Versatile Data Kit

Antoni Ivanov, Staff Engineer at VMware working on the open source Versatile Data Kit, argued at Conf42 Kube Native 2023 that data engineering is missing the thing software engineering takes for granted: APIs. A table that a BI dashboard or an ML model reads from is an interface between two applications, and it deserves a schema, written semantics, SLOs and a release process, just like a REST endpoint. The second half shows how VDK lets a platform team bolt those guarantees onto data pipelines without data engineers having to learn Docker.

He opens with Moneyball, the Oakland Athletics and on-base percentage, to make the obvious-but-true point that data beats gut feeling. Then he gets to the part where the data has to actually be correct.

## Where are the APIs in a data pipeline?

He walks through an e-commerce example. Every application throws off data: the OLTP database, Kafka events, log files, click streams, metrics. Data teams ingest that into a data lake (Snowflake, Redshift and friends), transform it into a dimensional model, train models, and feed BI tools and data-driven products. Each arrow in that diagram is two applications communicating, so each is an API, and in his view almost none of them are treated as one. The source side is the worst: the application developer who owns the OLTP schema rarely thinks of it as a published interface.

His API for a dataset has three parts, shown with a single All Products entity:

- **Schema**: product_id as a UUID, name as a string, category, price as a decimal.
- **Semantics**: product_id unique across all records, name a non-empty string with the latest official name, category from a predefined list, price a positive decimal in a given currency. Be as specific as possible.
- **Access**: SQL tables, pandas DataFrames, Parquet or Arrow.

## What does an SLO for a table look like?

Semantics become accuracy rules, and accuracy rules become data accuracy SLOs. Add the more familiar ones: availability (his example, the products table queryable 99.9% of the time) and freshness (inventory changes visible in the table within one hour). How fresh is fresh enough depends on the consumer: hours for some, seconds for others. Put API and SLOs together and you have what the industry calls a data contract; he points to Chad Sanderson's blog posts for the long version.

## How does the DevOps cycle map onto data work?

Flatten plan, code, build, test, release, deploy, operate, monitor, and the data journey drops in: plan is discovering and exploring data, code and build are ingestion and transformation logic in SQL or Python, deploy is putting the data to use in reports and models, operate and monitor is managing the data so it stays accurate, secure and available.

The friction he describes is a wall between teams. Data teams know the domain and optimise for speed; infrastructure and operations teams optimise for reliability and security. When the lines blur you get stalled development on one side and inefficient operations on the other.

## What does Versatile Data Kit actually do?

VDK is an SDK for writing data jobs in Python and SQL (he compares it to Spring for data), plus a control service and operations UI that deploy and monitor those jobs on Kubernetes. It integrates with Snowflake, Postgres, MySQL and Spark for heavy lifting. The key bit is plugins that intercept both data and metadata.

Demo one: a data team keeps writing SQL big enough to knock over the shared database. Instead of finding out in production, the platform team installs a query-validation plugin that intercepts every statement and rejects ones over a size threshold, so the developer gets the error while running the job locally. "The query wouldn't leave their work environment," Antoni Ivanov said at Conf42 Kube Native 2023. The same hook can enforce data quality rules and data API checks as the model is being written.

Demo two: the control service builds jobs through Docker images, so the operations team can extend the builder image to run standard system tests and strip unneeded execution privileges before any job is released. Fail the tests and the job never deploys. Data engineers never see the containerisation, cron jobs or Kubernetes objects.

He is candid that APIs for data are an open problem and that much of this is direction rather than finished product, and he asks for input on the project's GitHub.

## Who should watch?

Data platform engineers and SREs who inherited the data team's pipelines, and anyone trying to turn data contracts from a slide into something enforced.

## Related Conf42 talks

- Antoni Ivanov's companion talk on [DataOps as a service](https://www.conf42.com/DevOps_2023_Antoni_Ivanov_dataops_aas) at Conf42 DevOps 2023.
- Agita Jaunzeme on [DataOps and data mesh best practices](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh) at Conf42 DevOps 2023.
- David Joyce on [scalable data pipelines with Argo Workflows](https://www.conf42.com/Kube_Native_2022_David_Joyce_scalable_data_pipelines_argo_workflows) at Conf42 Kube Native 2022.

[Watch Antoni Ivanov's talk](https://www.conf42.com/Kube_Native_2023_Antoni_Ivanov_devops_data_ml_engineering)

[Watch the talk on YouTube](https://youtu.be/4oI1y81R-7g).

## Watch the talk

[Applying DevOps practices in Data and ML Engineering](https://www.conf42.com/Kube_Native_2023_Antoni_Ivanov_devops_data_ml_engineering) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
