# Health insurance claims run in nightly batches, and Kubernetes fits that shape

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/healthcare-claims-ansible-to-argocd-eks

In short: Shiva Kumar Chinnam (Rialtic) at Conf42 Kube Native 2024 on moving healthcare claims processing from Ansible on bare metal to EKS and Argo CD

Health insurers collect claims all day and process them in one big batch overnight, which means infrastructure that sits idle for most of the day. At Conf42 Kube Native 2024, Shiva Kumar Chinnam, Senior Cloud Engineer at the insurance technology startup Rialtic, walks through how a large health insurer moved its claims processing from Ansible scripts on bare metal to Amazon EKS with Argo CD, and halved its downtime in the process.

The case study comes from a conversation with a colleague at a large health insurance company rather than from Shiva's own employer, and the talk is a gentle introduction, so expect the migration story and the reasoning rather than configs.

## How does a claim actually move?

Shiva's explanation of the domain is the most useful part for outsiders. A patient gets care; the provider, a doctor or a hospital, files a claim with the insurer, which the industry calls the payer. The payer checks each claim against healthcare policies, from simple rules (nobody gets three knee replacements, there are only two knees) to multi-step rules that vary by state and by programme, such as Medicare or Medicaid. Payers also send claims to specialist processing companies, which is where Rialtic works: claims come in, get processed, and go back.

The scale is the reason it matters. His slides put US healthcare at a $4.5 trillion economy in 2022, with the highest healthcare spend per person in the world.

## What did the old setup look like?

Two on-premises data centres, Java binaries built in GitHub CI, pulled from a registry and deployed straight onto bare-metal machines by a patchwork of Ansible and shell scripts. With a microservices architecture, that was a lot of code to maintain. Ansible ran from engineers' laptops, local changes did not always get committed, and deployments happened once a week inside maintenance windows that took a data centre down.

## What changed on Kubernetes?

The new stack is EKS with GitOps: manifests and Helm charts in Git, Argo CD deploying from the registry to the cluster. That alone fixed the uncommitted-change problem and gave a clear change control trail.

The gains Shiva reports:

- **50% reduction in downtime**, mostly from rolling updates replacing maintenance windows, plus self-healing when an instance fails.
- **Canary deployments** to test a new version on a slice of traffic before full rollout.
- **Cost savings on the nightly batch**, by scaling the infrastructure up once a day for processing and back down afterwards with EKS autoscaling.
- **Spark jobs via Airflow**, using its Kubernetes operators so DAGs run jobs inside the cluster.
- Easier Datadog integration for real-time monitoring, and RBAC for security and compliance.

## Should every healthcare company do this?

Refreshingly, no. "Kubernetes is not really useful in all the use cases," Shiva Kumar Chinnam said at Conf42 Kube Native 2024. For a small application without a microservices architecture, he points to plain EC2 instances, Elastic Beanstalk or AWS Lambda instead.

For those who do go ahead, his order is assessment first, then planning (containerise, build pipelines, write Helm charts, automate with GitOps), a pilot with one microservice in a non-critical system, gradual scaling to the critical ones, and monitoring throughout. His outlook ties it to AI and ML: healthcare runs on data, and teams that build Kubernetes expertise now will be better placed for those workloads.

## Who should watch

Engineers new to healthcare who need the claims pipeline explained in ten minutes, and teams still deploying with Ansible from laptops who want a sober case for GitOps without hype.

## Related Conf42 talks

- Deepak Talasila on [AI for healthcare cost transparency](https://www.conf42.com/Kube_Native_2024_Deepak_Talasila_ai_platforms_cost_transparency), also at Conf42 Kube Native 2024.
- Pravesh Nikhare on [insurance rules processing](https://www.conf42.com/Cloud_Native_2025_Pravesh_Nikhare_insurance_rules_processing) at Conf42 Cloud Native 2025.
- Yuriy Bezsonov on [multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops), also at Conf42 Kube Native 2024.

[Watch Shiva Kumar Chinnam's talk](https://www.conf42.com/Kube_Native_2024_Shiva_Kumar_Chinnam_healthcare_kubernetes_data_processing)

[Watch the talk on YouTube](https://youtu.be/cbdqw-X0ZXg).

## Watch the talk

[Revolutionizing Healthcare Data Processing with Kubernetes: Enhancing Reliability and Efficiency](https://www.conf42.com/Kube_Native_2024_Shiva_Kumar_Chinnam_healthcare_kubernetes_data_processing) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
