# Kubernetes from Go with client-go, from a node list to a CRD

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/client-go-pods-deployments-crds

In short: Mohamed Abdelrhman (Kotal) at Conf42 Golang 2024 on driving Kubernetes from Go with client-go, api and apimachinery, up to CRDs and operators

Everything kubectl does, your Go program can do too, and that is where Kubernetes tooling starts. At Conf42 Golang 2024, Mohamed Abdelrhman, Senior Software Engineer at Kotal, live-codes the path from an empty directory to a Go program that lists nodes, creates a pod and a deployment, and then defines a brand new resource type with a CRD.

It is a beginner-friendly, hands-on talk. If you have written YAML for years but never touched the Go client, this is the gentle on-ramp.

## Which libraries do you actually need?

Three, and the talk opens by untangling them. client-go is the primary library for talking to the API server: create, modify, delete. k8s.io/api is where the Kubernetes object types are defined, so when client-go creates a pod it is building one of those types. apimachinery is the utility belt around both: selectors, schemes, list and create options, object metadata.

## How does a Go program connect to the cluster?

Mohamed's version: build the kubeconfig path from your home directory, turn it into a REST config with clientcmd's BuildConfigFromFlags, and hand that to kubernetes.NewForConfig to get a clientset. No cluster handy? He recommends kind, which runs a cluster on your machine in Docker. There are many ways to get a clientset, he admits, this is simply the one he is most comfortable with, and in a real tool you would make it a singleton instead of rebuilding it on every call.

The smoke test lists nodes through the CoreV1 interface and prints their names, matching what kubectl get nodes shows. One small trap appears right away: several packages are called v1, so the apimachinery one gets imported as metav1.

## Pods, then deployments, and the one tricky bit

Creating a pod is a struct literal (object metadata with the name demo, a spec with a single nginx container) passed to the pods client of the default namespace with create options. kubectl get pods confirms it is running.

The deployment is the same idea with more nesting: two replicas (passed as a pointer to an int32, because of course), a label selector matching app: demo, and a pod template carrying the labels and an nginx container called web. If you have written the YAML, the shape is familiar. What is not familiar is which package each piece comes from. "The tricky here is to know which interface to use with which," Mohamed Abdelrhman said at Conf42 Golang 2024: the deployment spec is apps/v1, object metadata is metav1, the template is core/v1. Get that mapping into your head and secrets, services and watchers all follow the same pattern.

## When the built-in resources are not enough

The best demo of the talk is a CRD for a resource called BurgerStand, with properties for location, capacity and whether it is open, namespaced, with a short name for kubectl. Applying an instance before the CRD exists fails, because the API server has never heard of a burger stand. Apply the CRD first and the same manifest goes through, and kubectl get returns your new kind like any other object.

A CRD alone only stores desired state. To act on it you need a custom controller, which Mohamed leaves as homework with a pointer to Kubebuilder (and controller-runtime in his resources). Controller plus CRD gives you an operator, and he closes on OperatorHub.io, where ready-made ones such as cert-manager live.

## Who should watch?

Go developers about to write their first Kubernetes tool, CLI or operator, and platform engineers who want to know what sits under the operators they install. If you already ship controllers, you will not learn much new. The code is in [mohamed-abdelrhman/conf42-k8-with-go](https://github.com/mohamed-abdelrhman/conf42-k8-with-go).

## Related Conf42 talks

- Rohit Mishra on [Kubernetes operators in depth](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.
- Natalie Pistunovich on [a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database).
- Matan Cohen on [local Kubernetes development with Skaffold and Helm](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development).

[Watch Mohamed Abdelrhman's talk](https://www.conf42.com/Golang_2024_Mohamed_Abdelrhman_kubernetes)

[Watch the talk on YouTube](https://youtu.be/gnWkTtprFsc).

## Watch the talk

[Go for Kubernetes](https://www.conf42.com/Golang_2024_Mohamed_Abdelrhman_kubernetes) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
