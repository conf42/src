# DevOps means self-service, and Crossplane hides the 500 lines of YAML

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/crossplane-internal-developer-platform

In short: Viktor Farcic (Upbound) at Conf42 Cloud Native 2022 on internal developer platforms as the point of DevOps, demoed with Crossplane and Argo CD

Handing a developer an AWS account and a Kubernetes manual is not shifting left, it's shifting blame. At Conf42 Cloud Native 2022, Viktor Farcic, Developer Advocate at Upbound (the company that founded Crossplane), argued that the one thing that matters in DevOps is self-service: an internal developer platform (IDP) that wraps the ops tooling into services application developers can consume without becoming experts. Then he skipped most of his slides and built one live.

## What is DevOps actually for?

Say DevOps and people list tools: containers, Kubernetes, CI/CD, monitoring, infrastructure as code, service mesh. Farcic's point is that those are operations tools. DevOps is about making application developers self-sufficient, and no single person can master that whole list. Viktor Farcic said at Conf42 Cloud Native 2022: "We cannot shift left by saying, now you do it."

The alternative is services. Need a cluster? There's a form with three or four fields. Need an application? Same. Ops, SREs and platform people stop answering Jira tickets for clusters and put that knowledge into the platform instead. The payoff he lists is the usual set of delivery metrics: shorter lead time, higher deployment frequency, lower MTTR and change failure rate.

## Why does the API have to be Kubernetes?

His IDP has a user interface (web, CLI, IDE, whatever people use), an API, desired state in Git, and actual state in the providers: AWS, Azure, Google, on-prem, Splunk, Elastic. The contested part is the API: "that API must be Kubernetes, simply because that's the only API that we have today that is widely accepted."

He's careful about what that means. This Kubernetes cluster is not where your applications run; they might be on Lambda, VMs or RDS. It's a control plane. Custom resource definitions describe what something can be in your company, such as what a cluster means there, custom resources in Git say what something is, and controllers converge the actual state to match. Argo CD or Flux syncs Git into the cluster; Kubernetes syncs the cluster into the world.

At that point he abandons the slides, "because I get nervous speaking for too long without touching my keyboard."

## The demo: a cluster from a short manifest

As a developer, he writes a short manifest for a CompositeCluster, a Crossplane composite resource definition someone in ops already prepared. He picks the AWS composition and asks for medium nodes and a minimum of three. Done by hand, he reckons, that's around 500 lines of YAML or HCL. A second resource, GitOps, asks for Argo CD in that cluster pointed at his repository.

He pushes to Git. Argo CD picks it up, Crossplane does the rest. (He did it in advance, as it takes 20 to 30 minutes.) Behind the short manifest: an EKS cluster, node group, subnets, IAM roles and policy attachments, plus Helm charts so the cluster is production-ready on arrival. Argo CD is already running inside it, empty, waiting.

## What the ops side writes

The operator's half is a composite resource definition with an OpenAPI schema (id, version, node size, minimum nodes) and one or more compositions implementing it for EKS, GKE or AKS. The composition maps user-facing words to provider details, so small, medium and large become specific t3 instance types. The developer never sees it.

## An app with a database, in 30 lines

Next he copies about 30 lines of YAML into the apps directory Argo CD watches: an App claim (a backend with an image, host and port) and an SQL claim for PostgreSQL on AWS that writes its connection string into a secret the app reads. Commit, push. Argo CD shows two manifests; Crossplane expands them into a deployment, service, ingress, VPC, subnets, internet gateway, security groups, route tables, a DB subnet group and an RDS instance. The app is ready first; RDS takes about ten minutes, as RDS does.

The split is the lesson: developers push short YAML to Git, and the complexity lives in compositions owned by the people who understand it.

## Who should watch

Platform teams figuring out what their platform's API should be, and anyone still provisioning clusters from tickets. The abstract mentions Backstage; the demo sticks to Crossplane and Argo CD, with the UI layer left as an exercise. Crossplane is open source and was donated to the CNCF.

## Related Conf42 talks

- Leonardo Murillo on [GitOps across clouds with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) at Conf42 Cloud Native 2021.
- George Hantzaras and Dan Mckean on [self-service DBaaS in an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform).
- Ramesh Patel on [Argo CD and event-based microservices on Kubernetes](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices), at the same event.

[Watch Viktor Farcic's talk](https://www.conf42.com/Cloud_Native_2022_Viktor_Farcic_only_thing_that_matters_in_devops)

[Watch the talk on YouTube](https://youtu.be/FXHredN-q5A).

## Watch the talk

[The Only Thing That Matters In DevOps Is...](https://www.conf42.com/Cloud_Native_2022_Viktor_Farcic_only_thing_that_matters_in_devops) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
