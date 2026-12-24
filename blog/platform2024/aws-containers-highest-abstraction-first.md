# Containers on AWS, picked by where the responsibility line sits

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/aws-containers-highest-abstraction-first

In short: Chakkree Tipsupa (AWS) at Conf42 Platform Engineering 2024 on choosing between App Runner, ECS, EKS, Fargate and EC2 by shared responsibility

AWS has a lot of ways to run a container, and Chakkree Tipsupa, Solutions Architect at AWS, admits as much: his slides count 34. His way through them at Conf42 Platform Engineering 2024 is the shared responsibility model: each service from ECS to App Runner moved the line between what AWS runs and what you run a bit higher. His rule of thumb comes at the end: start with the most managed option and only drop down a layer when you have a reason.

This is an AWS speaker explaining AWS services, with a live App Runner demo; it is an orientation talk for teams new to containers on AWS, not an in-depth look at any one service.

## Three layers: registry, orchestrator, compute

He sorts the options into layers. Amazon ECR holds images, with scan-on-push or scheduled scans and version tracking. The orchestrator is Amazon ECS, Amazon EKS or AWS App Runner (third-party options such as Red Hat's exist, but are out of scope). Compute is AWS Fargate, the serverless option, or EC2 instances.

The opening statistic is AWS's own: nearly 80% of all cloud containers run on AWS.

## How the responsibility line moved, 2013 to 2021

The history section is the clearest part of the talk:

- **2013:** customers installed Docker on EC2 and ran their own Kubernetes or Mesos control planes on more EC2. Running instances to manage your instances "just felt so wrong," as he puts it.
- **2015, ECS:** AWS takes the orchestrator. You still own load balancers, auto scaling, CI/CD for both images and application, and patching of the OS, runtime and agent.
- **2017, Fargate:** no instances to launch or patch. Load balancing, scaling and pipelines are still yours.
- **2018, EKS:** a managed Kubernetes control plane, on EC2 or Fargate, for customers already running self-managed Kubernetes.
- **2021, App Runner:** AWS takes the load balancer, auto scaling and CI/CD too. You bring source code from GitHub or an image in ECR.

## What does App Runner look like in practice?

The demo pushes a tagged Docker image of a small hotel room management app to a private ECR repository, then creates an App Runner service from it: an IAM role so App Runner can pull the image, CPU and memory size, the port, auto scaling from one instance up to 25, public or private endpoint, and outbound networking to an RDS database in another VPC. Creation takes 7 to 10 minutes in his case, and the result is a URL. No instances, no Fargate tasks in sight. He adds room four on the fourth floor through the web UI and it lands in the database.

## How do you choose?

His comparison has three axes. Operational complexity and flexibility rise together: low for App Runner, medium for ECS, high for EKS, which can run anything in the CNCF ecosystem. Scaling is automatic on request count for App Runner, while ECS and EKS scale on CPU, memory, load balancer request count or custom metrics. Cost optimisation is limited for App Runner, since AWS runs it on ECS with Fargate under the hood, but high for ECS and EKS with Reserved Instances, Savings Plans and Graviton.

Portability is the tiebreaker: ECS is proprietary, so workloads that must move between clouds or on-prem lean to EKS. Otherwise, "always start your experiment with the highest abstraction first," Chakkree Tipsupa said at Conf42 Platform Engineering 2024. Need control over scaling? Move to ECS. Need the CNCF toolbox? EKS.

## Who should watch

Developers and small platform teams deploying their first containers on AWS, and anyone who has to explain to a manager why Kubernetes is not the only answer. Experienced EKS operators will know all of it.

## Related Conf42 talks

- Maish Saidel-Keesing on [growing your company with AWS container services](https://www.conf42.com/Cloud_Native_2022_Maish_SaidelKeesing_grow_aws_container_services) at Conf42 Cloud Native 2022.
- Samuel Baruffi on [bootstrapping clusters with EKS Blueprints](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints).
- Samuel Baruffi on [just-in-time EKS nodes with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter).

[Watch Chakkree Tipsupa's talk](https://www.conf42.com/Platform_Engineering_2024_Chakkree_Tipsupa_containers_aws_run)

[Watch the talk on YouTube](https://youtu.be/JE_8rjDRwwA).

## Watch the talk

[Want to Run Containers on AWS? Here’s How!](https://www.conf42.com/Platform_Engineering_2024_Chakkree_Tipsupa_containers_aws_run) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
