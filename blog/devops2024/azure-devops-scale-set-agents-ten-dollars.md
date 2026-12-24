# Private Azure DevOps agents for about $10 each, on Microsoft's own image

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/azure-devops-scale-set-agents-ten-dollars

In short: Karol Pieciukiewicz (PwC) at Conf42 DevOps 2024 on private Azure DevOps agent pools built on VM scale sets, Packer and the runner-images repo

Network-isolated project, private endpoints everywhere, and a Microsoft-hosted agent that cannot reach any of it: that is the moment most teams discover they need private build agents. At Conf42 DevOps 2024, [Karol Pieciukiewicz](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents), Manager, Senior Azure Architect and Team Leader at PwC, showed how to build a self-hosted Azure DevOps agent pool on a virtual machine scale set, using the same image Microsoft builds its hosted agents from. His bill for a month with up to 15 agents: $150, roughly $10 per agent.

## Self-hosted or Microsoft-hosted: what actually decides it?

He compares the two on maintenance, integration and price. Microsoft-hosted is the easy path. "In Microsoft hosted you just use it, you do not care at all," Karol Pieciukiewicz said at Conf42 DevOps 2024. Self-hosted means you own updates, networking and tooling.

Integration is the deciding factor in his view. Microsoft-hosted agents cannot join your virtual network, and they have CPU and memory limits, so a firewalled workload or a heavy build pushes you to self-hosted whether you like it or not. On price, a self-hosted slot costs about $15 a month (with free slots for MSDN subscribers) plus whatever infrastructure you run it on, against about $40 a month for a Microsoft-hosted agent with infrastructure included.

## Which of the three private options should you pick?

He walks through three ways to run private agents:

- **Azure Container Instances**: one CLI command to set up, but you cannot build Docker images on it (a private Azure Container Registry pool is a workaround), and the agent is a single long-running instance. That last part bites: leftover settings, environment variables and tools from one build leak into the next, so pipelines start passing or failing depending on the order they ran in.
- **AKS with KEDA**: event-driven scaling on the build queue, all the Kubernetes self-healing, Docker builds with extra configuration. Powerful, but hard to set up; he reserves it for big projects expected to run two years or more.
- **Virtual machine scale sets**: harder than ACI, easier than AKS, scales up and down with the queue, builds Docker images and needs no extra scaling configuration. This is the one the rest of the talk builds.

## Don't write a golden image, borrow one

The hard part of a shared pool is the image. It has to serve .NET, Java, Node, data and cloud architecture teams, with many tool versions, and you cannot upgrade a tool on a whim without breaking somebody's build. His shortcut: the GitHub runner-images repository already contains the Packer definitions used for GitHub-hosted runners and Microsoft-hosted Azure Pipelines agents. As he put it, "you do not need to create this golden image because it's already created."

Packer spins up a temporary VM, runs the install scripts, runs the tests (each tool has a Pester-style check, for Terraform just a version call that must exit 0) and turns the VM into an image. That image goes into an Azure Compute Gallery as a numbered version, which solves the versioning problem: teams move to a new pool on version N+1 while the old pool stays until their pipelines are checked.

## The Terraform, step by step

The demo builds everything with Terraform from an Azure DevOps pipeline: shared image gallery, shared image (a container for versions, not an image itself), a Packer build via a null resource, an image version pointing at the Packer output, and the scale set. Two scale set settings matter: overprovisioning off and upgrade mode manual, both required for Azure DevOps to drive it. Instance count starts at one because Azure DevOps does the scaling.

Set the pipeline timeout high. The image build took about two hours in his run, which is also why his first attempt on a Microsoft-hosted agent died after an hour and a half with a disconnected agent. He rebuilt it from another private agent instead; a later 403 when fetching packages went away on a rerun.

## The pool settings worth knowing

In the Azure DevOps agent pool setup, turn on tearing down each VM after use, so every build gets a clean machine and the build-order bugs from ACI disappear. Standby agents set to zero saves money at the cost of a two to three minute wait for the first build. The idle-agent delay controls how long spare agents survive after the team goes home. A new pool takes around 15 minutes to become ready; his test Docker build finished in under two minutes.

## Who should watch

Azure DevOps admins who need agents inside a private network, and anyone tired of hand-maintaining a build VM. It is a practical walkthrough with source code on his AzureWay blog, not a survey of CI theory.

## Related Conf42 talks

- Travis Gosselin on [CI/CD efficiency with Azure pipeline templates](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure) at Conf42 DevOps 2024.
- Mert Coskuner and Cenk Kalpakoglu on [securing CI/CD runners](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners) at Conf42 Cloud Native 2024.
- Dmytro Prekrasnyi on [multiple Terraform projects in a mono-repo](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects) at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/jMnUVBo2EN8).

## Watch the talk

[Azure DevOps - Easy to Build Private Agents at Scale](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
