# Can you do GitOps with Terraform and no Argo or Flux?

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/terraform-gitops-without-argo-or-flux

In short: Jim Sheldon (Harness) at Conf42 Cloud Native 2022 on two Terraform repo layouts for Kubernetes, and whether a Git-driven pipeline counts as GitOps

Deleting a YAML file is the one change most Kubernetes CD pipelines quietly ignore. At Conf42 Cloud Native 2022, Jim Sheldon, Developer Advocate at Harness, showed two ways to lay out Terraform repositories for Kubernetes resources, and why the directory-per-environment layout turns a deleted file into a clean destroy instead of an orphaned deployment. He then asked the awkward question: is any of this actually GitOps?

It is a short, demo-heavy talk. The stack is Terraform, GitHub, Docker, the Terraform Kubernetes provider and Drone CI, with the podinfo microservice as the guinea pig.

## Why manage Kubernetes resources with Terraform at all?

There is no shortage of tools for Kubernetes manifests, and Sheldon admits Terraform is "yet another tool to add to the pile". His argument is organisational: if a team already lives in Terraform, the Kubernetes provider lets it manage deployments, stateful sets and services the same way it manages everything else. The workflow is not Kubernetes-specific either. He used the same pattern at a previous company with the GitHub provider, managing every GitHub repository as code.

Drone gets a short introduction: open source, container native, written in Go, started in 2012 and acquired by Harness in August 2020. It needs only a server and a runner, works with GitHub, Bitbucket and GitLab, and runs builds on Windows, Mac and ARM.

## Layout one: a tfvars file per environment

The first repository keeps one set of Terraform files and one tfvars file per environment, with pods in a demo-dev and a demo-prod namespace. Sheldon edits the message in the deployment file, commits to main, and Drone clones, sets the kube config, initialises and applies to dev. Promotion to prod is a Drone promotion of the same build, which runs the same steps with the prod tfvars file.

His verdict: it works well for a small set of tightly coupled resources, and when every environment runs all the time.

## Layout two: a directory per environment

The second repository has separate dev and prod directories with nearly identical files; the namespace in locals.tf is the main difference. The commit-and-apply loop looks the same. The difference shows up when he wants dev gone. He renames the file with a destroyed suffix (his habit, so it is obvious what is running), opens a pull request, Drone runs a plan that says it will destroy the deployment, and the merge removes it.

This is the bit worth the price of admission for anyone who has fought pruning in a CD pipeline. "If you delete a YAML file, your CD pipeline doesn't have it there. It can't run Kubectl delete on the file," Jim Sheldon said at Conf42 Cloud Native 2022. With Terraform, everything is an apply, and a removed file means Terraform removes the resource.

The directory layout also allows a pull request flow for prod, which the tfvars promotion did not, and tearing down dev when nobody uses it saves money.

## So, is it GitOps?

Sheldon holds his own demo against the four OpenGitOps principles: declarative, versioned and immutable, pulled automatically, continuously reconciled. He gives himself the first two. Pulled automatically, not really: the pipeline runs on commit and promotion events. Continuously reconciled, no: nothing compares the live state with the desired state between commits.

Rather than concluding that you therefore need Argo CD or Flux, he turns it into the question he wants the audience to leave with: can you follow GitOps without them? Not everything runs in a Kubernetes cluster, and Argo had a high-profile security vulnerability shortly before the talk. Git as the single source of truth still brings its benefits, whichever tool applies the change.

## Who should watch

Teams already on Terraform deciding how to structure environments, and anyone wondering whether their pipeline-driven setup deserves the GitOps label. Expect a practical demo with Drone, not a tour of reconciliation controllers. It is a Harness developer advocate showing Harness-owned Drone, and he says so.

## Related Conf42 talks

- Hila Fish on [Terraform practices](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices) at the same event.
- JJ Asghar on [using GitOps to wrangle clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects), also at Conf42 Cloud Native 2022.
- Roberth Strand on [achieving GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes) at Conf42 DevOps 2023.

[Watch Jim Sheldon's talk](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac)

[Watch the talk on YouTube](https://youtu.be/LKUEMz-qx9Q).

## Watch the talk

[Terraform, GitOps and Kubernetes: How to manage your infrastructure and applications as code](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
