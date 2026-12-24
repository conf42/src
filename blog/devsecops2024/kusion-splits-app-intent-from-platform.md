# Kusion lets developers ask for a database without knowing the instance class

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/kusion-splits-app-intent-from-platform

In short: Hoang Dinh Nguyen (Viettel Group) at Conf42 DevSecOps 2024 on Kusion, an open-source platform orchestrator that merges app intent with platform config

A developer who wants a MySQL database should not need to know that production uses `db.t3.large` and dev uses `db.t3.micro`. At Conf42 DevSecOps 2024, Hoang Dinh Nguyen, Cloud Engineer at Viettel Group and a contributor to the open-source KusionStack project, shows how Kusion, a platform orchestrator in the CNCF Sandbox, splits a deployment into what the application team wants and what the platform team decides, then merges the two into one spec per environment.

He works on Viettel's cloud platform services, including its Kubernetes engine, cloud observability and the internal developer platform (IDP), so the problem he describes is one he deals with daily.

## What went wrong with "you build it, you run it"?

Nguyen starts with a history lesson. DevOps was meant as a cultural shift, better collaboration between developers and operations. In practice, many companies used it to push as much operational load as possible onto developers. Add the sprawl of cloud-native tools (Kubernetes, Terraform, Istio and friends) and a developer who only wants to change an environment variable or fix a basic database setting has to learn a toolchain first.

He lists the symptoms on three sides. Developers are overloaded with infrastructure knowledge they do not need. The platform team becomes a bottleneck and coordination across teams gets harder. Security perimeters get harder to define, and the blast radius of a mistake is potentially huge. Platform engineering, a team that builds the IDP as a product for its internal customers, is his answer, and Kusion is the orchestration piece of it.

## Who writes what?

This is the core of the talk, and it is a clean division of labour.

- **Developers write an AppConfiguration**: the workload and its accessories, such as a database, monitoring or storage. They say they need MySQL; they do not say which instance class.
- **Platform engineers write Kusion Modules**: standardised, reusable building blocks with defaults. His example module defines MySQL on AWS with a default of size 20 on `db.t3.micro`, a `smallClass` of size 50 on `db.t3.small`, and a `largeClass` on `db.t3.large`.
- **Platform engineers also define Workspaces**: a workspace maps to a real target environment, typically a Kubernetes cluster plus an optional cloud provider, with the environment's settings attached, such as the secret store provider, the region and a reference to the cluster's kubeconfig.

Kusion merges the developer's intent with the workspace configuration into a Spec. Hoang Dinh Nguyen said at Conf42 DevSecOps 2024 that "this spec acts as a single source of truth corresponding to one, one to one the environment's actual infrastructure." The same AppConfiguration then deploys to staging and production, and the environment decides the database size.

## What does the workflow look like?

Three steps: write, generate, apply. Platform engineers write modules and workspaces, developers write the AppConfiguration, and Kusion generates the Spec. Before apply there is a preview step that shows the diff of resources about to change, which is the moment you notice a deleted database before it is actually deleted. Apply then creates or updates both the Kubernetes resources and the cloud provider resources.

## How does it fit into an IDP?

In his IDP picture, Kusion is the platform orchestrator between the developer control plane (IDE, version control, a portal such as Backstage) and the resource plane. The developer pushes the AppConfiguration to Git; the CI pipeline builds and tests the image; the CD pipeline reads the AppConfiguration and the platform's modules and deploys the app plus whatever infrastructure it needs. Changing the database size, adding a second database or removing one becomes a change to a config file.

Today Kusion is a CLI you call from your pipelines. Nguyen says that brings limits around credential management, visibility of resources, permission management and integration with other systems. The proposed fix is Kusion 2.0, a long-running server with REST endpoints that a developer portal can call, with a Backstage plugin planned. At the time of the talk that server was still upcoming.

## Who should watch?

Platform engineers designing the contract between app teams and the platform, and anyone comparing platform orchestrators. The talk is conceptual, with config snippets rather than a live demo, and the module-plus-workspace model is worth borrowing even if you never run Kusion.

## Related Conf42 talks

- George Hantzaras and Dan Mckean on [an internal developer platform on Kubernetes](https://www.conf42.com/Cloud_Native_2024_George_Hantzaras_Dan_Mckean_internal_developer_kubernetes) at Conf42 Cloud Native 2024.
- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at Conf42 DevOps 2023.
- Caio Medeiros Pinto on [smooth platform engineering adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption) at Conf42 DevOps 2024.

[Watch Hoang Dinh Nguyen's talk](https://www.conf42.com/DevSecOps_2024_Hoang_Dinh_Nguyen_developer_platform_kusion)

[Watch the talk on YouTube](https://youtu.be/iaOjAkLgXgM).

## Watch the talk

[Internal Developer Platform and Kusion: Optimize the software development process](https://www.conf42.com/DevSecOps_2024_Hoang_Dinh_Nguyen_developer_platform_kusion) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
