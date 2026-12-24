# An enterprise data platform, built up one component at a time

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/enterprise-data-platform-writer-pipeline-portal

In short: Raja Chattopadhyay (Capital One) at Conf42 Cloud Native 2024 on growing a data lake into a platform with writers, pipelines, a catalog and a portal

Every data platform starts as an S3 bucket and a promise. At Conf42 Cloud Native 2024, Raja Chattopadhyay, Engineering Manager at Capital One, starts from exactly that and adds one component per problem until he has a full enterprise data ecosystem: a data writer, a governed pipeline, a catalog with access control, a transformation platform, a portal and a path for machine learning. Each piece is justified by the specific mess the previous version leaves behind.

It is a reference architecture talk. The diagrams are marked as illustrations, not an actual implementation, so expect a design walkthrough rather than a tour of Capital One's production stack.

## What goes wrong with a plain data lake?

In its simplest form a data lake is storage where structured and unstructured data is written and read. Raja lists three problems that show up immediately: publishers write in disparate formats (Parquet here, CSV there), consumers don't know where to read from, and data arriving at intervals makes a comprehensive view hard.

The first fix is a standard way in. A **data writer** gives each sub-organisation its own area of the lake, authenticates the publisher and the dataset it writes to, and organises data as delta files plus aggregates, partitioned and stored as Parquet, with Iceberg or Hudi where you need transactions. A matching **data reader** serves consumers based on their identity and the datasets they may see.

## Who reads the data, and from where?

Consumers come in four kinds: data analysts, data scientists, applications, and the ones you don't know about yet. Raja keeps a bucket for that last group on purpose, because somebody always invents a new way to use the data. Batch consumers read from the lake, real-time ones from a database or low-latency store, and the unknowns need custom sinks. Tools differ too: APIs for real-time access, notebooks for data scientists, dashboards and SQL for analysts.

That brings three new problems: keeping data consistent across sinks, duplicated effort to write to each of them, and stopping unauthorised access.

## The pipeline is where governance lives

The answer is a **data pipeline** between first-class storage (the lake and the stream) and everything downstream. Its jobs, orchestrated by something like Airflow:

- **Governance**: schema checks, quality checks and scans for sensitive data.
- **Routing** to the right sinks, with mechanisms to make sure data is eventually written.
- **Light transformation**, such as data type changes.

Batch data goes to the lake first and is also routed to the streaming platform; real-time data goes to the stream first and is batched before landing in the lake. The steps are plug and play, so new governance checks can be added later without every platform implementing its own. A **catalog** (DCAT is the suggested model) makes data discoverable and stores routing rules, and tag-based access control decides who can read what.

## Shared compute, a portal and a feature store

Left alone, every team builds its own compute, capacity goes unused, everyone maintains their own infrastructure and nobody does DataOps the same way. A **data transformation platform** takes scripts through CI/CD, runs them on on-demand compute, grants data access based on the job's context, and hands results back to the data writer.

The **data portal** ties it together for humans, with tiered onboarding so publishing isn't blocked on paperwork: tier 1 just publishes, tier 2 adds basic governance like schema, tier 3 adds data quality. Machine learning reuses the same pieces: raw data in the lake, a transformation job that extracts features into a feature platform (lake storage plus a serving API, perhaps with a low-latency cache), a training job, and offline predictions written back to the lake. Real-time prediction is explicitly out of scope.

## The cloud-specific bits

The closing section lists AWS challenges with options rather than prescriptions: one central account for data versus an account per sub-line of business, scanning sensitive data and encrypting, masking or deleting it so a breach yields little, keeping historical data on premise versus migrating it, tagging every service with its sub-LOB for billing, and CDMC as a governance standard. The last item is the one teams forget. Raja Chattopadhyay said at Conf42 Cloud Native 2024: "Cloud is someone else data center." Each account has soft and hard limits, so capacity still needs planning.

## Who should watch

Architects and data platform leads at large organisations who need a vocabulary and a component map for the platform they are building. If you want code or a migration story with numbers, this is not that talk.

## Related Conf42 talks

- Ismael Hommani and Charles-Alban Benezech on [data mesh](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.
- Satish Mane and Rajeev Jaiiswal on [building an open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse).
- Akshay Jain on [an AWS streaming data pipeline at scale](https://www.conf42.com/Cloud_Native_2024_Akshay_Jain_aws_streaming_pipeline), at the same event.

[Watch Raja Chattopadhyay's talk](https://www.conf42.com/Cloud_Native_2024_Raja_Chattopadhyay_building_modern_enterprise)

[Watch the talk on YouTube](https://youtu.be/2VTODlp16Ig).

## Watch the talk

[Building a Modern Enterprise Data Ecosystem on Cloud: Challenges and Opportunities](https://www.conf42.com/Cloud_Native_2024_Raja_Chattopadhyay_building_modern_enterprise) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
