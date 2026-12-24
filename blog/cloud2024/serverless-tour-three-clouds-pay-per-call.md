# A 101 tour of three clouds, and why serverless bills by the call

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/serverless-tour-three-clouds-pay-per-call

In short: Artem Lebedev (Microsoft) at Conf42 Cloud Native 2024 on AWS, Azure and GCP basics, serverless pay-per-use, and lock-in, security and cost traps

Serverless boils down to one billing rule: you pay for function calls, not for servers sitting around waiting for them. At Conf42 Cloud Native 2024, Artem Lebedev, Software Engineer at Microsoft with more than ten years in the trade, gave a compact overview of the three big cloud platforms, what serverless buys you, and the three problems that follow you there: data protection, vendor lock-in and cost.

This is a first talk, and it says so. If you already run Lambda in production, you know the material. If you are a developer, student or manager who wants the map before the territory, it is a tidy half hour.

## What do the three clouds actually offer?

Lebedev walks through Amazon Web Services, Microsoft Azure and Google Cloud Platform with a top five for each. For AWS: EC2, RDS, S3, Lambda and CloudFront, with AWS described as having customers in 190 countries, more than 200 services and over half of the global public cloud share. For Azure: Virtual Machines, Blob Storage, Azure Kubernetes Service, Azure Functions and Azure Active Directory, plus the OpenAI models Azure exposes to application developers. For GCP: Compute Engine, Cloud Storage, BigQuery, Google Kubernetes Engine and its AI and machine learning suite.

The useful part of the comparison is how much the lists rhyme. Every vendor has rentable VMs, durable object storage, managed Kubernetes and a function runtime. The names change; the shapes don't. That symmetry matters later, when he gets to lock-in.

## What does serverless buy you?

His definition is the plain one: serverless is a way of getting on-demand backend services where you pay for code execution rather than for maintaining infrastructure. The three benefits he lists are scalability (automatically adapting to changing workloads, riding through traffic spikes), cost-effectiveness and performance tooling. The cost argument is the one that lands best on low-traffic workloads. As Artem Lebedev said at Conf42 Cloud Native 2024, "We just don't pay if we don't use".

## Who runs on this, at what scale?

Three case studies anchor the abstractions:

- **Amazon** uses its own cloud, including Lambda, EC2 and S3, to absorb traffic spikes on Prime Day and Black Friday.
- **Kaiser Permanente** uses Microsoft Azure to collect and analyse data from medical devices and to run telemedicine, for a patient base of 12.4 million.
- **Supercell**, the studio behind Clash of Clans, built its entire game infrastructure on AWS. Each player starting a game needs a server-side session, so server count has to grow with players. It runs EC2 across multiple availability zones and stores up to ten terabytes of game event data per day, scaling down during quiet periods.

Note that the Supercell example is classic elastic EC2 rather than functions. The talk uses it to show elasticity in general, which is fair, but don't expect a serverless architecture walkthrough here.

## What goes wrong once you move?

Three challenges, each with a short prescription:

- **Security and compliance.** When the provider manages the servers, protecting health records or financial data gets harder, and HIPAA and GDPR still apply. His fix: follow the provider's security guidelines, run regular security audits, and enforce strong identity and access management.
- **Vendor lock-in.** Vendor-specific logic makes switching from AWS to Azure or GCP expensive. His answer is cloud-agnostic building blocks, containerisation and microservices, so moving stays possible.
- **Cost management.** Pay-per-use is only cheap if you watch it. He points to AWS Cost Explorer and Azure Cost Management, plus resource cleanup, budget alerts and regular reviews of usage patterns to rightsize. A function that costs nothing at idle can still cost plenty when someone forgets it in a loop.

## Where is it heading?

The closing trends are edge computing (lightweight serverless functions running on edge devices, close to the IoT data), AI and machine learning integrated into cloud platforms (Azure's access to GPT-4 and DALL-E being his example), and hybrid and multi-cloud. On multi-cloud his summary is the honest pitch for it: "In other words, you use the best each cloud provider can offer you."

## Who should watch

Newcomers to cloud, people choosing between AWS, Azure and GCP for the first time, and anyone who needs a vocabulary refresher before a migration meeting. Experienced serverless engineers can skip it; there is no code, no architecture walkthrough and no benchmark.

## Related Conf42 talks

- Tal Melamed on [serverless security](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security), the deeper version of the first challenge.
- Lawrence Finn on [breaking out of a single cloud](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar), for the lock-in question in practice.
- Sam Williams on [building a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days).

[Watch Artem Lebedev's talk](https://www.conf42.com/Cloud_Native_2024_Artem_Lebedev_cloud_computing_serverless)

[Watch the talk on YouTube](https://youtu.be/ijoEIfs6XLQ).

## Watch the talk

[Cloud Computing and Serverless Programming](https://www.conf42.com/Cloud_Native_2024_Artem_Lebedev_cloud_computing_serverless) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
