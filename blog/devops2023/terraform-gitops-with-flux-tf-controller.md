# Terraform in a pipeline is CI/CD; GitOps means a controller reconciles it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/terraform-gitops-with-flux-tf-controller

In short: Roberth Strand (Amesto Fortytwo) at Conf42 DevOps 2023 on real GitOps for Terraform with Flux and the TF-controller on Kubernetes

Putting your Terraform in Git and running it from a pipeline is good automation, but it is not GitOps. Roberth Strand, Principal Cloud Engineer at Amesto Fortytwo and a maintainer of the OpenGitOps project, made that case at Conf42 DevOps 2023 and then showed how to get the real thing: Terraform modules reconciled by a Kubernetes controller, using Flux and the TF-controller from Weaveworks.

Strand is home alone with his dog for the recording, so the demo has a small risk of barking. It survives.

## Why is a Terraform pipeline not GitOps?

GitOps, coined by Weaveworks in 2017, describes an operating model, not a storage location. Roberth Strand said at Conf42 DevOps 2023 that if you put stuff in Git and run pipelines, "it's just CI CD at that point." GitOps is about the continuous deployment part: you stop writing imperative steps for where and how to deploy.

The OpenGitOps working group under the CNCF pinned that down as four principles:

- **Declarative.** You describe how the system should look, not the steps to get there.
- **Versioned and immutable.** Each desired state supersedes the previous one in full, so you keep a complete history and can roll back. Git fits, but an S3 bucket or Azure blob storage would too.
- **Pulled automatically.** Software agents fetch the desired state; nobody pushes it.
- **Continuously reconciled.** Agents keep making the observed state match the desired state.

Kubernetes is where this works best today, simply because the tools exist there. The two big ones, Argo CD and Flux, are both graduated CNCF projects. The demo uses Flux, because the Terraform tooling is built on it; Argo CD users can still do Terraform, just not with these tools.

## How do Flux and the TF-controller fit together?

Flux is a set of controllers. The source controller pulls the latest state from version control into the Kubernetes API, the Kustomize controller applies plain or Kustomize-templated manifests, and the Helm controller manages Helm releases. The TF-controller sits on top: it uses the source controller to fetch your HCL and adds a Terraform custom resource, so a root module becomes an object in the Kubernetes API.

It also handles lifecycle. If you do not configure a backend, the Terraform state is kept in the cluster as a secret (fine for demos, not what you want in production). The plan is stored as a secret too, which matters: an unsaved plan can produce a different result the next time you run apply. And resources can declare dependencies on each other.

## The demo: from hello world to a dependency chain

On a local kind cluster, watched through k9s, Strand bootstraps Flux against his own GitHub repository, with the TF-controller installed by a Helm release in the same bootstrap. A Kustomization that depends on the Flux system one avoids complaints about the missing CRD.

The first Terraform object is a greeting module, a hello world that takes inputs and writes the output to a Kubernetes secret. It is set to approve plans automatically, and he explains why: Roberth Strand said at Conf42 DevOps 2023, "I feel that the entire idea behind Gitops is that deployment should be continuous and it should just work."

The second example is closer to real life. A shared resources root module creates Azure resource groups, a virtual network and security groups, using Terraform Cloud as the backend, and exports the subnet ID and resource group name to a secret. A workload module that builds a VM depends on it, reads those outputs as variables and takes its admin password from a secret created out of band. Each run spins up a runner pod, executes, then disappears. The workload waits on its dependency, then runs on the next reconcile, set to a minute.

## Why should a platform team care?

Strand builds platforms on Kubernetes, and his point is about the people. Many infrastructure engineers find a programming language a steep climb but are comfortable with Terraform. If they write a module with clean inputs and outputs, the platform team can run it continuously through this machinery without anyone learning a new language.

## Who should watch

Platform engineers who already run Flux and want Terraform under the same reconciliation loop, and anyone whose team says it does GitOps because the HCL lives in a repo.

## Related Conf42 talks

- Ismael Hommani and Clement Loiselet comparing [Flux and Argo CD](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd) at the same event.
- Jim Sheldon on [Terraform, GitOps and Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at Conf42 Cloud Native 2022.
- Leonardo Murillo on [multicloud GitOps with Crossplane and Flux 2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2).

[Watch Roberth Strand's talk](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes)

[Watch the talk on YouTube](https://youtu.be/uWpE_rKilM8).

## Watch the talk

[How to achieve (actual) GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
