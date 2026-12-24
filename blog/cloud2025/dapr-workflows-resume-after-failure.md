# Dapr workflows let a crashed job resume instead of restarting

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/dapr-workflows-resume-after-failure

In short: Siri Varma Vegiraju of Microsoft at Conf42 Cloud Native 2025 on Dapr workflows, activities and replay for long-running jobs that survive pod failures.

Your ETL job has processed one and a half files out of ten when the pod dies. Does it start again from row zero? At Conf42 Cloud Native 2025, Siri Varma Vegiraju, a software engineer at Microsoft, showed how his team uses Dapr workflows so long-running jobs resume from the last completed step, without the team having to build and run a checkpointing engine of its own.

It is a focused talk with a working .NET demo and a look at the production setup on Kubernetes.

## The scenario everyone has lived through

Siri's example is concrete. A storage account holds ten files of 100,000 rows each, every row a VM ID that needs to be looked up to find which service it belongs to. The job finishes the first file, gets 50,000 rows into the second, and the pod dies. Restart from the start of the second file and you redo 50,000 rows. At 20 or 30 files a day, fine. At hundreds or thousands, failures are an inherent part of cloud workloads and that strategy does not scale.

The obvious fix is checkpointing every offset. The less obvious cost is everything behind it: schema, transactions, the database, schema versioning, observability, and what happens when the checkpoint store fails. Building that generically, Siri says, is a multi-month effort, and checkpointing is hardly a new problem. Hence looking for something off the shelf.

## Sidecar plus state store

Dapr, the Distributed Application Runtime, runs as a sidecar next to your service, one per pod. Your service talks to it over HTTP or gRPC, so the app can be in Go, Node, Python, .NET or Java. Besides workflows, Siri points out the service-to-service invocation building block (retries and permissions handled by the sidecar) and publish/subscribe to the broker of your choice.

The workflow building block has three parts: an SDK that enforces the contracts the engine needs, the workflow engine itself, and a state store. The store can be Cosmos DB, Redis, Cassandra and others, and swapping it is a change to a YAML component file, because the SDK never sees the store's internals.

## Activities are the unit of replay

In a Dapr workflow, an activity does the actual work (call an API, run business logic) and the workflow orchestrates activities. Each has an input and an output. In Siri's scenario, one activity reads a file and returns its rows; then one activity per row takes a VM ID and returns a service name, so 100,000 rows mean 100,000 activities.

For each input and activity combination, the engine stores the output. When the workflow restarts after a crash, Dapr sees that a combination already has an output and returns it instead of running the activity again. That is the checkpoint, for free.

The demo proves it with console logging: run the sidecar (HTTP port 3500, gRPC 4001), start the workflow, watch both activities log, kill the app, restart without rescheduling, and the file-reading activity no longer logs. Only the VM metadata step runs.

## What production looks like

The Kubernetes setup Siri's team runs includes the Dapr Sentry service for certificates, the Placement service to distribute workflows and activities across Dapr hosts, Azure Cosmos DB as the state store reached via managed identity, Prometheus for metrics and Application Insights for logs. One gotcha worth the price of admission: authenticating with managed identity makes the Dapr container slower to start, so the default timeout is not enough and needs raising.

## Who should watch

Backend engineers writing batch or ETL jobs that take hours, and anyone about to hand-roll a checkpoint table. If you already use Temporal or Durable Functions, this shows how Dapr's model compares.

## Related Conf42 talks

- [Christophe Gigax on shaping new architectures with Dapr](https://www.conf42.com/Kube_Native_2025_Christophe_Gigax_dapr_architectures_cloudnative) covers the other building blocks.
- [Bharat Vishal Tiwary on serverless workflow orchestration on AWS](https://www.conf42.com/DevOps_2025_Bharat_Vishal_Tiwary_aws_serverless_workflow) is the managed-service alternative.
- [Siri Varma Vegiraju's Platform Engineering 2024 talk on network telemetry security](https://www.conf42.com/Platform_Engineering_2024_Siri_Varma_Vegiraju_network_telemetry_security) is more from the same speaker.

[Watch Siri's talk](https://www.conf42.com/Cloud_Native_2025_Siri_Varma_Vegiraju_workflow_dapr_failure)

[Watch the talk on YouTube](https://youtu.be/8BAopDelEkg).

## Watch the talk

[Enhancing Workflow Reliability with Dapr: Techniques to Minimize Failure Costs](https://www.conf42.com/Cloud_Native_2025_Siri_Varma_Vegiraju_workflow_dapr_failure) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
