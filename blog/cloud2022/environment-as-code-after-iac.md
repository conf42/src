# Infrastructure as code builds the Lego bricks, not the toy

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/environment-as-code-after-iac

In short: Adarsh Shah (zLifecycle) at Conf42 Cloud Native 2022 on how software engineering history shaped infrastructure, and why environment as code comes next

Your Terraform is declarative and idempotent; the Jenkins pipeline that runs twelve Terraform stacks in the right order is neither. At Conf42 Cloud Native 2022, Adarsh Shah, founder and CEO of zLifecycle, traced how each big software engineering practice eventually reached infrastructure, and argued that the next step is environment as code: one declarative definition of a whole environment, reconciled by a Kubernetes-style controller.

## Which software practices has infrastructure already borrowed?

He starts by noting that software itself borrows: waterfall from construction, lean from Toyota, incident handling from airlines. Then he walks a timeline of six practices, roughly dated: version control in the 1970s, deployment pipelines around 1991, microservices around 2005, containers around 2013, Kubernetes in 2014 and GitOps in 2017. The first three have already reached infrastructure through infrastructure as code.

- **Version control.** Application code stopped living on whoever deployed last long before infrastructure did, which kept being clicked together in consoles. IaC put it in source control. His advice: everything goes in, even the bash script you run once in a while.
- **Pipelines.** IaC pipelines bring static analysis and unit tests, then temporary environments for compliance, integration, security and smoke tests, then production deployment and another smoke test. Changes become repeatable and auditable.
- **Microservices.** One Terraform root with networking, EC2, S3 and the database means one state file and slower runs as you grow. Splitting into separate runs (networking, then compute or Kubernetes or Postgres, then Kubernetes add-ons) gives loosely coupled pieces you can change alone.

## Where does micro-IaC break down?

The split creates a dependency graph, and someone has to walk it. With today's tools that means hand-rolled pipeline logic in Jenkins or CircleCI that runs networking first, then the cluster, then the add-ons, and also handles teardown and partial failures. Adarsh Shah said at Conf42 Cloud Native 2022: "You have to write a lot of custom code to provision an entire environment."

He is careful about scope: for a simple setup, plain IaC and a pipeline do the job. The pain starts with many divergent environments, each with networking, databases, SageMaker, Kubernetes clusters and buckets, and it typically ends with a dedicated team babysitting pipelines.

## What is environment as code?

His definition: an abstraction over IaC that declares an entire environment, paired with a control plane that tracks state for the whole environment and the relationships inside it, detects drift and reconciles, keeping loose coupling, idempotency and immutability at the environment level. Adarsh Shah said at Conf42 Cloud Native 2022: "So infrastructure as code automates various Lego pieces." Environment as code automates how the pieces connect into the toy, and the toy is what a product team wants.

## Borrowing package managers, Kubernetes and GitOps

The remaining three practices map onto that idea.

- **Package managers.** Containers, Helm and Kustomize tamed dependencies between microservices. Environment as code packages every component in an environment with the dependencies between them. His example is zLifecycle's own format, a Kubernetes custom resource listing the environment name, team and components, each with a type (Terraform here) and a `dependsOn`, such as EKS depending on networking.
- **Kubernetes controllers.** A control loop observes the environment, detects drift from the desired state in Git and reconciles, running each Terraform component in order with its own state while tracking state for the environment as a whole. He recommends an approval step showing the plan first, because reconciliation can mean destroying things, and you do not want that happening to a database unreviewed.
- **GitOps.** Push the environment definition to a branch, run validation, open a pull request, get it approved, merge; the control plane watches the repository and builds the environment.

## Who should watch

Platform teams running many environments out of a tangle of Terraform stacks and pipeline glue. It is a conceptual talk with a clear timeline and one example format from the speaker's own company, not a product demo or a tool comparison.

## Related Conf42 talks

- Adarsh Shah's earlier talk [from IaC to environment as code](https://www.conf42.com/DevSecOps_2021_Adarsh_Shah_From_IaC_to_Environment_as_Code) at Conf42 DevSecOps 2021.
- Hila Fish on [Terraform practices, the good, the bad and the ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at the same event.
- Robert Hoffmann on [coding infrastructure instead of configuring it](https://www.conf42.com/Cloud_Native_2022_Robert_Hoffmann_configuring_infrastructure_coding) at the same event.

[Watch Adarsh Shah's talk](https://www.conf42.com/Cloud_Native_2022_Adarsh_Shah_history_application_development_infrastructure)

[Watch the talk on YouTube](https://youtu.be/HNdF8wlwL34).

## Watch the talk

[History of Software Engineering & how it applies to Infrastructure](https://www.conf42.com/Cloud_Native_2022_Adarsh_Shah_history_application_development_infrastructure) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
