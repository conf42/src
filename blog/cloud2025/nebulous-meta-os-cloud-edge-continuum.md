# A meta operating system for the cloud-to-edge continuum

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/nebulous-meta-os-cloud-edge-continuum

In short: Pawel Skrzypek of 7bulls.com at Conf42 Cloud Native 2025 presents NebulOuS, an open source EU project that places apps across Kubernetes clusters from cloud to edge.

Your app is probably already running on a cloud continuum, you just haven't called it that. At Conf42 Cloud Native 2025, Pawel Skrzypek, software architect at 7bulls.com, gave an update on NebulOuS, a Horizon Europe research project building a meta operating system that decides where each part of an application should run across public clouds, private data centres and edge sites, then keeps moving it as conditions change.

The abstract promised to explain what the heck fog is. The talk delivers that, then gets specific about Kubernetes.

## The continuum you already use

Pawel defines the cloud continuum as the traditional cloud extended to every entity that stores, processes or generates data: public clouds, private clouds and data centres, fog, IoT devices, edge sites, multi-access edge computing (MEC) and micro data centres near users. Multi-cloud and hybrid cloud are subsets; the continuum is the mix-and-match of all of them.

His everyday example is the smartphone or smartwatch app. Input, output and some processing happen on the device, heavy lifting happens in a cloud. Placing each piece well cuts latency to the user and uses resources better.

## What "meta operating system" means here

A meta OS, in Pawel's terms, is an operating system that extends beyond one server or one cluster and spans devices and clouds. NebulOuS is a consortium of research organisations, industry partners and end users who supply real applications to test it.

The project covers several layers:

- **Modelling**: a unified way to describe the continuum's resources, application requirements and data streams, with quality of service attached.
- **Optimisation**: compare offerings across the continuum with multi-criteria decision methods, pick the best set of resources, and keep reconfiguring.
- **Security and SLAs**: with many providers involved, NebulOuS adds smart-contract-based service level agreements.

Execution is all Kubernetes. NebulOuS deploys the application to clusters that may sit in a public cloud, a private data centre or a MEC location, collects metrics on response time and processing, and redeploys when a utility function (the goal measure of deployment efficiency) says it can do better.

It is open source under the Mozilla Public License 2.0, and the project publishes research papers and training material alongside the code. Pawel also pointed to open calls, with 1.35 million euro across nine grants for outside organisations that want to adapt an existing continuum application to NebulOuS.

## The use case: a fund run by algorithms

The demo application is Omphalos Fund, an alternative investment fund registered in Luxembourg that has been run by AI algorithms since January 2022. Its infrastructure spans two public clouds, a private data centre and a direct connection to the broker, which makes it a real continuum workload rather than a lab toy. Pawel showed its performance against benchmarks, including a maximum drawdown he put at 3% against over 30% for the NASDAQ from January 2022. Those are the speaker's figures for his project's use case, so weigh them accordingly.

## Who should watch

Platform engineers juggling clusters in more than one place, researchers in edge and fog orchestration, and anyone curious whether cross-cloud placement can be automated end to end. If you want a hands-on deployment walkthrough, the project website and technical reports are where Pawel sends you.

## Related Conf42 talks

- Pawel's earlier [Autonomous Multi-Cloud serverless deployment and optimized management](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment), with Alicja Reniewicz, shows where this line of work started.
- Karthik Mohan Muralidharan's [Bridging the Edge-Cloud Divide](https://www.conf42.com/Rustlang_2025_Karthik_Mohan_Muralidharan_edge_cloud_divide) covers orchestration patterns at the edge.
- Adrienne Tacke's [Multi-Cloud Magic](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters) takes the database view of multi-cloud clusters.

[Watch Pawel Skrzypek's talk](https://www.conf42.com/Cloud_Native_2025_Pawel_Skrzypek_thinking_vision_groundedness)

[Watch the talk on YouTube](https://youtu.be/SayTIUPve-Y).

## Watch the talk

[Have your head in the clouds while keeping your feet firmly on the ground](https://www.conf42.com/Cloud_Native_2025_Pawel_Skrzypek_thinking_vision_groundedness) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
