# Start on App Runner, graduate to ECS and Fargate when the startup grows

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/app-runner-first-ecs-later

In short: Maish Saidel-Keesing (AWS) at Conf42 Cloud Native 2022 on taking a startup from an App Runner website to ECS and Fargate as needs grow

Most container platform talks start with the cluster. Maish Saidel-Keesing, Senior Enterprise Developer Advocate on the Amazon ECS service team at AWS, started his Conf42 Cloud Native 2022 talk with a three-person startup that just needs a website by Friday. His pitch: begin with AWS App Runner, where the build system, pipeline, load balancer and autoscaling are AWS's problem, and move to Amazon ECS and AWS Fargate once the company needs private data and background work.

It is an AWS story told through an imaginary company, AnyCompany, with a live App Runner demo in the middle. Expect a guided tour of AWS services, not a neutral comparison.

## Who is AnyCompany and what do they need?

AnyCompany promises to take any product to market in under eight weeks. The founders are Scott (CEO and, by necessity, CMO), Diane (CTO) and Alice (VP of engineering, still a coder). Their six-month plan is topped by one item: a web presence, fast.

Alice's requirements are relatable. Containers, because she trusts them. No infrastructure to babysit. Something that copes with load if the product takes off. "And the most important thing as a developer, git flow for life," Maish Saidel-Keesing said at Conf42 Cloud Native 2022.

## What does App Runner actually run?

App Runner takes either an image from Amazon ECR (public or private) or a source repository such as GitHub, and handles the path from a push to a running service. You configure CPU and memory, the port, a health check, autoscaling and deployment mode (manual, or automatic on every new image tag or commit).

Under the hood, the container runs as a Fargate task in an AWS-managed VPC across several subnets. Users resolve the service through Route 53 to a Network Load Balancer, a managed router spreads requests across containers, and outbound calls go through a managed NAT gateway. Autoscaling is driven by concurrent requests per container. Saidel-Keesing notes App Runner can scale down to zero when nobody is calling, so there is nothing to pay for idle requests. He is upfront that App Runner was a fairly new service, built on mature AWS building blocks.

The sweet spot he describes: stateless web applications and REST APIs serving HTTP, long-running, with state in an external store such as DynamoDB or RDS.

## The demo: a boilerplate site becomes AnyCompany's

Alice clones a Node.js boilerplate site, a script adds a Dockerfile and a build script, and the image goes to a private ECR repository tagged both latest and with a timestamp. A second script rebrands the template, a rebuild leans on Docker layer caching, and the push is quick because most layers are already there.

In the App Runner console, the service is wired to the ECR tag, so every push deploys. He walks through the options that matter: an IAM role to pull from ECR, an optional instance role for calls to AWS APIs, encryption with an AWS-owned or your own key, public networking or a custom VPC, and a custom domain via a Route 53 record instead of the default awsapprunner.com name. Deployments are blue-green: the old version keeps serving until health checks pass on the new one, which is why the live site briefly still shows the unbranded template.

## When does ECS enter the story?

Six months later AnyCompany has teams, customers and two new requirements: security (no customer PII on the front page of the New York Times) and data that has to be stored and processed. App Runner's VPC support lets the front end reach a private RDS database without exposing it to the internet, and ECS on Fargate runs the background tasks that turn that data into business insight.

His ECS primer is compact. ECS is the managed control plane, Fargate the managed data plane, so there are no AMIs or container hosts to maintain. A task is one or more containers, identical tasks form a service that ECS can attach to a load balancer, and services live in a cluster. "A cluster is simply a logical grouping," Saidel-Keesing said. Tasks run on EC2 or Fargate, with EC2 Spot, Fargate Spot and Savings Plans for cost.

Fair warning: this part is brief. The abstract suggests a longer ECS and Fargate growth story, while the talk spends most of its time on App Runner.

## Who should watch

Small teams choosing their first AWS container service, and anyone who wants a quick feel for App Runner's console and deployment model. Engineers already running ECS in production will find little new.

## Related Conf42 talks

- Raja Ganesan on [cluster autoscaling with Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter) at the same event.
- Zachary Conger on [local microservice development with remote Kubernetes assist](https://www.conf42.com/Cloud_Native_2022_Zachary_Conger_local_microservice_development_remote_kubernetes_assist), also at Conf42 Cloud Native 2022.
- Marco Antonio Silva on [modernisation specs for the cloud](https://www.conf42.com/Large_Language_Models_LLMs_2026_Marco_Antonio_Silva_modernization_specs_cloud) at Conf42 LLMs 2026.

[Watch Maish Saidel-Keesing's talk](https://www.conf42.com/Cloud_Native_2022_Maish_SaidelKeesing_grow_aws_container_services)

[Watch the talk on YouTube](https://youtu.be/zdkSsOeuelE).

## Watch the talk

[Grow Your Company with AWS Container Services](https://www.conf42.com/Cloud_Native_2022_Maish_SaidelKeesing_grow_aws_container_services) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
