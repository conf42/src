# Cloud agnostic starts with the database you didn't pick

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/four-decisions-for-cloud-agnostic-apps

In short: Handoyo Sutanto (Lyrid) at Conf42 Cloud Native 2022 on four engineering decisions for cloud-agnostic apps and what portability costs up front

The lock-in usually arrives on day one, the day you pick a database that only one cloud runs. At Conf42 Cloud Native 2022, Handoyo Sutanto, CEO and CTO of Lyrid, laid out the four engineering decisions his company made to run on several public clouds at once: control your stack, hide cloud APIs behind abstraction libraries, design microservices to be replaceable, and rehearse your migration every month. He also lists what that costs.

He defines cloud agnostic as using two or more public clouds for your workloads, and comes to it as a platform engineer with more than 15 years of building cloud systems, from data centres up.

## Why bother with more than one cloud?

His case for it: freedom over tooling, choice on region and price, scaling that follows the workload (Lyrid leans on Kubernetes autoscaling), and long-term savings because you can switch providers when a better deal appears. Those are the promises; the useful part of the talk is how to earn them.

## Decision one: a stack you control

Before writing any code, pick technologies that exist everywhere. Compute, storage, database and network are, in his words, the lifeblood of the application. The classic trap is a managed database that only runs on one vendor: the easiest to integrate, the hardest to move. His advice is to start small with a distributed database you run yourself, open source, with high availability and redundancy, which can grow without downtime and spread across clouds later.

## Decision two: abstraction libraries everywhere

Wrap anything that might need to move behind a generic interface. ORMs are the familiar example (Prisma for Node.js, SQLAlchemy for Python, Entity Framework for .NET), and Lyrid applies the same idea to messaging. Its job distribution runs on Google Pub/Sub but can switch to AWS SQS or a self-hosted Redis pub/sub, which is how the team moves workloads that need global distribution or on-premises deployment.

## Decision three: replaceable microservices

Embrace distributed architecture and small components that run on any system, with distributed storage that keeps copies for durability and recovery. During development he asks one test question of every service. Handoyo Sutanto said at Conf42 Cloud Native 2022: "Can this same code or API run on another cloud platform? If not, why is that?" Then fix the answer before production.

## Decision four: rehearse the move

Most teams end up on one region and one provider anyway. The fourth decision is a plan B: pick a target cloud or technology and run the migration as a test about once a month, starting small with the pieces that move easily.

## What does Lyrid's own stack look like?

Kubernetes as the base, MongoDB and MinIO for data and object storage. A MongoDB instance inside each Kubernetes cluster acts as a globally distributed read-only cache. Build and deploy jobs are spread through Google Pub/Sub, with Redis pub/sub as the drop-in for development and for customers who need more security.

The demo is his own product. He deploys a Next.js template whose `package.json` has no cloud SDK at all, just a Lyrid definition file. The source lands in MinIO, container builds run on Lyrid's cluster, and the platform creates the cloud-specific services, for example AWS Lambda. After adding an IAM role for each cloud account and setting the execution policy to all clouds, refreshing the endpoint shows requests load balancing between AWS, Google Cloud and Lyrid's own Kubernetes cluster.

## What does portability cost?

He is upfront about it. Without one provider's security model, zero trust becomes the baseline: never trust, always verify, HTTPS everywhere, with cert-manager and Let's Encrypt between machines, plus container scanning, hardening and RBAC on the clusters. Every extra cloud costs integration time because providers differ in small ways; on AWS his team found Kubernetes ingress load balancers come with public DNS names instead of public IPs. Monitoring is cloud-specific, so they standardised on Prometheus and Grafana. And there is complexity, a slightly higher upfront cost, and data transfer charges that are hard to predict.

Handoyo Sutanto said at Conf42 Cloud Native 2022: "Just like everything else in the world, nothing is perfect, not even cloud agnostic."

## Who should watch

Architects weighing multi-cloud against the convenience of one provider's managed services, and anyone writing the "can we leave AWS?" section of a risk register. Expect principles plus a vendor demo, not a migration war story.

## Related Conf42 talks

- Gilbert Cabillic on [instant provisioning and hot migration across clouds](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment) at the same event.
- Abhay Dutt Paroha on [building a cloud-agnostic application](https://www.conf42.com/Cloud_Native_2024_Abhay_Dutt_Paroha_cloud_agnostic_application) at Conf42 Cloud Native 2024.
- Leonardo Murillo on [multi-cloud GitOps with Crossplane and Flux](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) at Conf42 Cloud Native 2021.

[Watch Handoyo Sutanto's talk](https://www.conf42.com/Cloud_Native_2022_Handoyo_Sutanto_freedom_flexibility_going_cloud_agnostic)

[Watch the talk on YouTube](https://youtu.be/2H_2tEfZeeY).

## Watch the talk

[The Power of Freedom & Flexibility: 4 Keys To Going Cloud Agnostic](https://www.conf42.com/Cloud_Native_2022_Handoyo_Sutanto_freedom_flexibility_going_cloud_agnostic) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
