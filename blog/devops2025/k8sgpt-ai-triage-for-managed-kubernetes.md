# K8sGPT turns cluster errors into fixes, and your LLM can stay local

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/k8sgpt-ai-triage-for-managed-kubernetes

In short: Kosseila Haddalene of cloudthrill at Conf42 DevOps 2025: K8sGPT's analyzers, AI backends, anonymisation and operator mode on a managed OCI cluster.

K8sGPT is less magic than its name suggests, and that is the good news. At Conf42 DevOps 2025, Kosseila Haddalene, founder and principal consultant at cloudthrill, showed that the real value of the CNCF project sits in its built-in analyzers, which encode SRE knowledge about what to check on each Kubernetes resource, while the LLM only turns those findings into readable suggestions. He then ran it against a managed Oracle OKE cluster with both OpenAI and a local Ollama model.

## The problem: every layer can break your PVC

Kosseila's example is a StatefulSet with a failing PersistentVolumeClaim on a managed cloud cluster. The cause could be the wrong storage class, a block volume formatted ext4 where XFS was expected, or someone changing a parameter in the cloud console on a volume the CSI plugin created. Correlating that across the stack takes deep knowledge of every layer, and the people who have it rarely write it down. Day zero feels great; day ninety, with a new Helm chart or operator landing from another team every week, does not.

His observation is that the jobs SREs struggle with (spotting patterns, translating noise into signal, predicting what fails next) are exactly the jobs language models are good at. So codify the repeatable failure modes and let a model explain them.

## The analyzers do the work, the model does the talking

K8sGPT ships with 19 analyzers, also called filters, covering pods, deployments, ReplicaSets, services, ingress, StatefulSets, nodes, network policies, PVCs and more. Each one pulls the relevant primitives from the API server and packages the result. `k8sgpt analyze` alone lists the problems and costs nothing. Add `--explain` and that package goes to an AI backend for a suggested fix, which is the moment, as Kosseila puts it, the counter starts running.

The flags he leans on most are `--filter` and `--namespace`, so a team responsible for one namespace in a busy multi-tenant cluster gets a short answer quickly instead of five pages. `--with-doc` attaches the Kubernetes docs for the resource, and the newer `--stats` flag shows how long each analyzer took. Backends are swappable with `--backend`: OpenAI is the default, and the list he showed includes Cohere, Hugging Face, Azure OpenAI, Amazon Bedrock, Google Vertex and OCI Generative AI. Running two backends on the same issue doubles as a second opinion and a homemade benchmark.

## Mind what leaves the cluster

There is an `--anonymize` flag that masks resource names before the payload goes out and restores them in the answer. Kosseila is candid that not every analyzer masks everything; he lists events, ReplicaSets, pods and PVCs among the gaps. He also points out that the CLI stores your backend API key in plain text in `~/.config/k8sgpt/k8sgpt.yaml`. His fix for both is the same: run inference privately in your own data centre, so there is nothing sensitive to leak and no key to sprawl.

Integrations extend the analyzers. `k8sgpt integration activate trivy` adds vulnerability and config audit reports, and in the demo the LLM summarised a Log4j CVE into an upgrade recommendation. Prometheus and Kyverno are supported too.

## Operator mode makes results a resource

The CLI runs on your machine. The operator, installed with Helm plus a secret for the API key and a K8sGPTConfig manifest, runs the analysis inside the cluster on its own and writes the suggestions into Result custom resources, which can feed a Grafana dashboard, a remote cache in S3 or Azure Blob, or Slack. Upgrading is a version bump in the manifest.

## The demo

On version 0.3.48, Kosseila adds an Ollama backend running a quantised Llama 3 on his laptop, then deploys a pod with a bad image name into a namespace called `broken`. OpenAI answers almost instantly; the local model takes its time and returns a broadly similar fix. His takeaway: pay for the hosted model where quality matters and keep routine or sensitive work local. He closes with K8sGPT's sibling project, a scheduler that uses K8sGPT insights to place workloads.

## Who should watch

Platform and SRE teams onboarding juniors to on-call, anyone running managed Kubernetes on OCI, EKS, AKS or GKE, and teams that want AI-assisted triage without shipping cluster details to a third party. Skip the first ten minutes if you already know your transformer history.

## Related Conf42 talks

- [Shai Almog on debugging containers with kubectl debug and KoolKits](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits), the hands-on manual version.
- [Amir Krayden on making logs work in Kubernetes incidents](https://www.conf42.com/Kube_Native_2024_Amir_Krayden_decoding_incidents_troubleshooting).
- [Sergey Pronin on Kubernetes, LLMs and the platform engineer](https://www.conf42.com/Platform_Engineering_2026_Sergey_Pronin_kubernetes_llm_engineer).

[Watch Kosseila Haddalene's talk](https://www.conf42.com/DevOps_2025_Kosseila_Haddalene_kubernetes_ai_troubleshooting)

[Watch the talk on YouTube](https://youtu.be/CqozFYxfqJs).

## Watch the talk

[Give Your managed kubernetes Troubleshooting Skills a Superpower with AI and K8sGPT](https://www.conf42.com/DevOps_2025_Kosseila_Haddalene_kubernetes_ai_troubleshooting) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
