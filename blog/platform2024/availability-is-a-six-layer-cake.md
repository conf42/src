# Microservices won't buy your nines alone; availability is a six-layer cake

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/availability-is-a-six-layer-cake

In short: Ilya Kaznacheev (Capgemini) at Conf42 Platform Engineering 2024 on why high availability spans application, platform, data, infra and hardware

The popular recipe for high availability has three steps: migrate to microservices, question marks, profit. At Conf42 Platform Engineering 2024, Ilya Kaznacheev, Lead Cloud and Applications Architect at Capgemini and a former Google Developer Expert on Cloud, fills in the question marks: availability is a stack of layers, from application code down to the cable under the street, and your nines depend on every one of them cooperating.

He earned the view the hard way. One of his recent projects was building a public cloud provider from scratch, with Kubernetes as a service at its core, which put him on the side of the layers most application teams never get to see.

## Why aren't microservices enough?

Because the application is only the top layer. Kaznacheev compares microservices to sagas: fine in theory, often poor in practice, because the real world is more complicated than the books. Splitting a spaghetti monolith into "separated spaghetti balls" does limit the blast radius when one part fails. But an elegant service mesh on a platform that falls over still falls over.

At the application layer his checklist is the familiar one, said plainly:

- **Avoid single points of failure** and keep modules independent.
- **Redundancy**: run more replicas, scale them up for Black Friday and down for the summer lull so the AWS bill shrinks with traffic.
- **Load balancing**, from round robin to CPU-aware routing, plus dynamic scaling.
- **Reduce dependencies**: talk over APIs, never a shared database; be careful with shared libraries and magic variables; keep one domain's features in one service, or you build a distributed monolith.
- **Go asynchronous** where chains of synchronous calls would cascade, using message-based or fire-and-forget event-based communication.

On redundancy he is refreshingly blunt. "This is our main tool, achieving higher availability and higher reliability. It's that simple. Humanity still not invented something better," Ilya Kaznacheev said at Conf42 Platform Engineering 2024.

## What do the lower layers give you for free?

The middle of the talk walks down the stack, and the point of each stop is the same: know the features the layer under you already offers, so you can lean on them instead of reinventing them.

**Platform.** Clustered systems such as Kubernetes, Kafka and Hadoop redistribute load when a node dies. Every Kubernetes worker node acts as a gateway into the cluster network, so losing node one doesn't lose the route to your pod on node two. Orchestration adds lifecycle control, autoscaling on CPU, requests or consumed messages, anti-affinity to keep replicas off the same node, and self-healing through health checks.

**Data.** Database replicas, broker replicas, backups for the day the data centre burns, and four kinds of caching: in-application, in-database, standalone (a Redis instance) and CDN. His CDN example will be familiar to anyone who has launched on social media: a thousand people hit your index page at once, and cached copies are what keep it up.

**Infrastructure.** Hot migration moves a VM with its memory and state to another host when the first one fails, which is great, and surprising if you didn't know it happens. Instance groups, software-defined networks, redundant software load balancers, replicated block storage and network-attached disks, which is how Kubernetes can remount a volume on another node after a failure.

**Hardware.** RAID, servers spread across racks, and more than one internet provider per data centre. Kafka's rack awareness is his example of layers working together: tell Kafka which brokers sit in which rack and it keeps replicas of a partition off the same rack. And on the network uplink: "A single physical cable is a single point of failure, that can be an angry excavator or something like that." It happens, he notes, again and again.

## The icing is global availability

On top of the cake sit the options for when a whole site goes away: a standby disaster-recovery data centre with constantly replicated data (plus a lot of rehearsal), cloud regions with three or more zones so a Kubernetes cluster spread across them loses only capacity, and global server load balancing over BGP anycast for businesses that cannot afford a city or country outage. A user in Japan lands on the nearest regional installation, a user in Mexico on another, and the same mechanism spreads heavy load across regions. YouTube is his example of an application built this way.

## Who should watch

Platform engineers and architects who own an availability target and want a checklist that goes below the application layer. It is a survey that stays broad rather than going deep on any single layer, and the three-line summary is the takeaway: availability is made of many levels, each level must cooperate with the others, and you design for all of them.

## Related Conf42 talks

- Rafal Leszko on [5 levels of high availability, from multi-instance to hybrid cloud](https://www.conf42.com/Site_Reliability_Engineering_2021_Rafal_Leszko_high_availability_multiinstance_hybrid_cloud) at Conf42 Site Reliability Engineering 2021.
- Ana Van Straaten on [preparing for disaster by going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at Conf42 Cloud Native 2022.
- Christian Elsen and Lerna Ekmekcioglu on [end-user connectivity for multi-region architectures](https://www.conf42.com/Site_Reliability_Engineering_2022_Christian_Elsen_Lerna_Ekmekcioglu_reliable_multiregion_arch) at Conf42 Site Reliability Engineering 2022.

[Watch Ilya Kaznacheev's talk](https://www.conf42.com/Platform_Engineering_2024_Ilya_Kaznacheev_availability_layers)

[Watch the talk on YouTube](https://youtu.be/gK0cY-zw3lI).

## Watch the talk

[Many Layers of Availability](https://www.conf42.com/Platform_Engineering_2024_Ilya_Kaznacheev_availability_layers) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
