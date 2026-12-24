# Multicloud as a move button for your containers

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/multicloud-container-move-button

In short: Gilbert Cabillic (ScaleDynamics) at Conf42 Cloud Native 2022 on provisioning across AWS, Azure, GCP and OVH and moving containers on metrics and carbon

Picking a cloud is easy. Changing your mind six months later is the expensive part. At Conf42 Cloud Native 2022, Gilbert Cabillic, founder and CEO of ScaleDynamics, demoed a container platform built around that problem: provision resources on AWS, Azure, Google Cloud or OVH from one console, deploy with one command, and move a running container to a different machine, region or provider with a button, guided by metrics that include an estimate of its carbon footprint.

It's a product demo from start to finish. What makes it worth a look is the set of criteria he uses for choosing where workloads should run.

## Why would one app need several clouds?

His framing: each application has different requirements, so the best place to run it changes. He cites a figure of 97% of companies needing multicloud and hybrid management, and lists the criteria behind those choices:

- **Performance**: CPU, RAM, GPU, disk type and speed, network.
- **Cost**.
- **Managed services**: a specific database or API only one provider offers.
- **Certification**: some workloads, such as medical data, must run on hosting certified for them.
- **Carbon footprint**, for companies that treat it as a requirement.

Add the shift from monolithic VMs to containers, with reusable components you can patch one at a time, and you get his pitch: containers, managed across clouds.

## How does provisioning work?

The platform has two parts: a web console for organisations, members and rights, projects, environments and API keys for CI/CD, and an SDK and CLI called Warp for Linux, macOS and Windows that developers use to deploy, build and read logs.

A project is whatever unit you choose: a backend, a website, a payment microservice. An environment says where it runs. When creating one you pick what to deploy (static hosting, a managed Node.js server, an HTTP service built from a Dockerfile, or a Node.js module called directly from JavaScript), then the provider, the region (London on AWS, in the demo) and a machine size from the catalogue. Click order and the machine is provisioned and configured to accept containers, with nothing else to set up. Shared resources exist for testing.

The demo deploy follows the getting-started guide, which promises a live Node.js server in under three minutes. He edits the hello message, runs deploy, and the platform builds the Docker image, ships it to the chosen resource, then sets up DNS and the TLS certificate. A testing domain is used when you don't give your own.

## What does the move button actually do?

He then moves the running Node.js container from the shared resource to a new AWS machine. Gilbert Cabillic said at Conf42 Cloud Native 2022: "So the move button is able to move across multicloud, multi cloud regions and is very flexible internally." It handles scaling up when load climbs, scaling down when it falls, and switching providers for cost or performance, say from a small AWS machine to a small Azure one.

On the hard part, he is brief: "The platform manage all the redirection of the traffic for you." The next deployment goes to the new resource automatically.

## When should you move?

The console shows per-container metrics: CPU load, memory, request counts, request execution time, data in and out, downtime and restarts. His rule of thumb: around 80% CPU means upgrade, back at 10% means downgrade, so you pay for the right size at the right time.

The carbon estimate is the unusual part. It's computed in real time from a model per resource type (CPU architecture and type, RAM, disk type and size) combined with the actual CPU load and the data sent and received. He compares it to Google's carbon footprint reporting, viewable by day, week and month. Moving to a different region becomes a carbon decision as much as a latency or cost one.

## Who should watch

Small teams who want multi-provider hosting without running Kubernetes themselves, and anyone thinking about carbon as a placement signal. The abstract's cost comparison and dynamic failover are not demoed in depth; the recording covers provisioning, deployment, the move and the metrics.

## Related Conf42 talks

- Handoyo Sutanto on [going cloud agnostic](https://www.conf42.com/Cloud_Native_2022_Handoyo_Sutanto_freedom_flexibility_going_cloud_agnostic), at the same event.
- Ana Van Straaten on [going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region).
- Katarzyna Wojdalska on [cutting the carbon footprint of websites](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites) at Conf42 JavaScript 2022.

[Watch Gilbert Cabillic's talk](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment)

[Watch the talk on YouTube](https://youtu.be/BVtSM68B6Vk).

## Watch the talk

[Instant provisioning and hot migration in a multi-cloud environment](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
