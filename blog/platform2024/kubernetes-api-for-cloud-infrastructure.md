# From days to minutes by making Kubernetes your infrastructure API

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/kubernetes-api-for-cloud-infrastructure

In short: Yuriy Bezsonov (AWS) at Conf42 Platform Engineering 2024 on infrastructure controllers and compositions with ACK, Crossplane and GitOps

Your pod deploys in minutes, then waits days for the database ticket. At Conf42 Platform Engineering 2024, Yuriy Bezsonov, Senior Solutions Architect at AWS, traces why application delivery on Kubernetes stalls on backing services, and shows how infrastructure controllers and compositions put both the runtime and its cloud resources behind one Kubernetes API.

## Why do some deployments take minutes and others days?

Bezsonov uses the retail sample app from the Amazon EKS workshop: UI, orders, checkout, carts, catalog and assets, backed by MySQL, Amazon DynamoDB, ElastiCache for Redis and Amazon MQ. Some of that lives in the cluster, some outside it. He then sorts delivery into three streams:

- **Kubernetes only**: manifests plus things Kubernetes already knows how to create, such as load balancers via Services and Ingress and EBS volumes via persistent volumes. Minutes.
- **Infrastructure as code with a handover**: a separate infrastructure monorepo where a platform or DevOps team approves the pull request that creates DynamoDB or S3. Hours.
- **Ticketing**: the developer files a ticket and the database team gets to it when it gets to it. Days.

Platform teams want consistent, secure, compliant, observable deployments. Developers want full ownership of their app including its backing services, fast. Both are reasonable.

## Step one: put infrastructure next to the code

He cites the AWS CDK best-practices guide: whoever owns the runtime should own the infrastructure, so both live in the same repository. Merge once, and two pipelines fire, one to the cluster and one to CDK, CloudFormation or Terraform. "Applying this practice reduces the deployment time from hours to minutes," Yuriy Bezsonov said at Conf42 Platform Engineering 2024.

## Step two: let Kubernetes manage the cloud

You could write an operator to manage external resources, but "writing your own operator, it is rather complex and what I would call undifferentiated heavy lifting." Pre-built infrastructure controllers do that job instead, exposing cloud services through the Kubernetes API with declarative configuration. The two he names are AWS Controllers for Kubernetes (ACK), built and supported by AWS, and Crossplane, the CNCF project with an extensible framework and a broad community.

## Do developers now need to be cloud experts?

No, and this is the best idea in the talk. With compositions the developer asks for a database instance and owns its configuration and lifecycle. The platform team decides what that means: on premises, PostgreSQL with Prometheus; on AWS, Amazon RDS with IAM and Amazon CloudWatch. Bezsonov notes IaC tools already do this, quoting the CDK docs on composition as the key pattern for higher-level abstractions and Terraform's modules. On Kubernetes, the CNCF platforms white paper points to KubeVela, built on the Open Application Model, and Crossplane.

The bonus of going through the Kubernetes API is the ecosystem: Helm or cdk8s for packaging, Argo CD or Flux for GitOps, Kyverno or Open Policy Agent for policy, applied to infrastructure the same way as to deployments.

## What does the reference solution do?

AWS's reference solution, published as a blog series with sample code, uses compositions and controllers to provision EKS clusters themselves from a management cluster via GitOps. Onboarding an app: the developer commits runtime and infrastructure config to an app repo, opens a PR to a central repo, the platform team approves, Flux reconciles, and Crossplane creates the RDS instance. One flow from line of code to running app.

## Who should watch

Platform teams building an internal developer platform on EKS, or anyone stuck between developers who want ownership and a ticket queue that will not give it to them. It is AWS-flavoured but the patterns transfer.

## Related Conf42 talks

- Leonardo Murillo on [multicloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2) at Conf42 Cloud Native 2021.
- Rohit Mishra's [deep look at Kubernetes operators](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- George Hantzaras and Dan Mckean on [self-service DBaaS in an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform).

[Watch Yuriy Bezsonov's talk](https://www.conf42.com/Platform_Engineering_2024_Yuriy_Bezsonov_kubernetes_deployment_api)

[Watch the talk on YouTube](https://youtu.be/FsoXZFafvD0).

## Watch the talk

[Kubernetes Deployment from Platform to API](https://www.conf42.com/Platform_Engineering_2024_Yuriy_Bezsonov_kubernetes_deployment_api) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
