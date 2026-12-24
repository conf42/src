# Elastic cloud plus the right API protocol is how you survive the spike

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/elastic-cloud-and-apis-for-traffic-spikes

In short: Himaja Sabbineni of Expedia Group at Conf42 Python 2025 on distributed computing, elasticity, gRPC, GraphQL and why REST still carries most integrations.

Black Friday doesn't care how your servers feel. At Conf42 Python 2025, [Himaja Sabbineni](https://www.conf42.com/Python_2025_Himaja_Sabbineni_performance_cloud_architecture), Senior Software Engineer at Expedia Group, made the case that surviving traffic spikes takes two things working together: cloud architectures that scale elastically, and APIs chosen for the job, with gRPC and GraphQL where they fit and REST still doing most of the work.

Set expectations: this is a high-level overview aimed at architects and decision makers, with no code and no Python despite the track. It works best as a framing talk for a team about to modernise.

## Spread the load, then package it

Sabbineni starts with distributed computing: spread workloads across many servers so no single machine becomes the bottleneck and uptime doesn't depend on one box. Her example is Netflix redistributing load across its global servers during big releases. Containerisation is the second pillar. Docker and Kubernetes put code, dependencies and configuration into portable containers so the same thing deploys the same way everywhere, which kills a whole category of "works on staging" bugs.

## Elasticity is where the savings are

The more interesting section is on elasticity, which she defines as allocating resources dynamically to meet changing demand. Dynamic scaling brings servers online during a flash sale and takes them away when it ends. A streaming platform scales up in the evening peak and down in the early morning. Her point is that elasticity cuts both failure modes at once: without it you either go down under load or over-provision and pay for idle machines the rest of the year. The abstract claims costs can drop by 30 percent; the talk treats that as an industry-level figure rather than a measurement from one system.

## Pick the protocol, and don't retire REST yet

On APIs she sets out the modern options. gRPC is a high-performance framework for low-latency communication, common between microservices. GraphQL lets clients ask for exactly the fields they need, so an e-commerce app fetches product details without dragging unrelated data along. Then comes the honest bit: despite both, she says over 80 percent of enterprise software systems still integrate over REST, for its simplicity and compatibility. Choosing an API style is a fit question, not a fashion one.

## What it looks like in practice

The industry examples are familiar but useful as a checklist. E-commerce platforms facing Black Friday need autoscaling to hold 99.9 percent uptime, and APIs for personalised recommendations, real-time inventory and payments. She cites the often-quoted finding that a one-second page delay can reduce conversions by up to 7 percent. Streaming services lean on scalable delivery and on APIs that analyse viewing preferences. In healthcare, APIs give secure access to patient records and automate scheduling and billing.

She also argues for a unified data ecosystem: APIs pulling purchase history, web analytics and supply chain data into one view so a retailer can predict trends and manage inventory. Her claim is that real-time data sharing lets businesses respond 40 percent faster to market changes; again, no source is given in the talk.

## The action list

Her closing steps are practical: audit the current infrastructure for bottlenecks, move dynamic workloads to scalable platforms (she names AWS, Azure and Google Cloud), use GraphQL or gRPC where performance matters, encourage teams to experiment, and keep cloud and API work within security standards and privacy regulation.

## Who should watch

Engineers and leads preparing a modernisation pitch who want the vocabulary in one place, and anyone new to cloud architecture. Engineers who already run autoscaling microservices won't find new mechanics.

## Related Conf42 talks

- [Navigating the World of API Gateways](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison) by Roman Rastiehaiev at Conf42 Cloud Native 2025, a comparison of open source gateways for the API layer.
- [Horizontal Autoscaling with Kubernetes](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) by Rob Richardson at Conf42 Kube Native 2022, the elasticity part made concrete.
- [Service Engine: Auto-provisioned REST, GraphQL & gRPC Services](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC) by Joe Wingard at Conf42 JavaScript 2021, all three protocols from one service.

[Watch Himaja Sabbineni's talk](https://www.conf42.com/Python_2025_Himaja_Sabbineni_performance_cloud_architecture) or the [YouTube recording](https://youtu.be/5CZr9hIbrWY).

## Watch the talk

[Maximizing Performance: Convergence of Cloud Architecture and API Integration in Modern Enterprises](https://www.conf42.com/Python_2025_Himaja_Sabbineni_performance_cloud_architecture) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
