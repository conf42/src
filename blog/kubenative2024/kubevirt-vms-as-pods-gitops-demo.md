# KubeVirt runs your stubborn VMs as pods, and Flux can ship them

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/kubevirt-vms-as-pods-gitops-demo

In short: Koray Oksay (Kubermatic) and Batuhan Apaydin at Conf42 Kube Native 2024 on KubeVirt, running VMs as Kubernetes workloads and deploying them with GitOps

Every container migration has that one app that refuses to move. At Conf42 Kube Native 2024, Koray Oksay, Kubernetes Consultant and trainer at Kubermatic, and Batuhan Apaydin, organiser of KCD Istanbul, show how KubeVirt lets that app stay a virtual machine while living in the same cluster, under the same tools, as everything else, then deploy a Fedora VM end to end with Flux and a Helm chart.

The abstract sets the stakes with the CNCF Annual Survey 2023: only 39% of respondents said they run containers for most or all production applications. The rest have a lot of VMs.

## Why put a VM inside Kubernetes at all?

Batuhan lays out the trade-off. Containers share the host kernel and are light; VMs carry a whole operating system and a hypervisor, which costs overhead but buys full isolation and compatibility with older workloads. Some applications need the VM model because of dependencies or architecture, yet teams still want the operational benefits of the container platform.

KubeVirt's answer is one platform instead of two. You manage VMs like any other Kubernetes resource, scale and restart them with familiar tooling, run legacy applications next to new microservices, and live-migrate running VMs between nodes without downtime during maintenance.

## How does a VM become a pod?

Koray walks the architecture. The virt-operator installs and manages the other KubeVirt components. The virt-controller watches VM resources and creates virtual machine instances (VMIs). Each VM runs inside its own virt-launcher pod on a node, and virt-handler, a DaemonSet on every node, handles lifecycle operations and migrations. Under the hood KubeVirt uses libvirt to talk to a hypervisor such as QEMU.

The important design choice: scheduling, networking and storage are delegated to Kubernetes. KubeVirt adds the virtualisation, the cluster does the rest, so VMs follow the same scheduling and resource management as containers.

## The demo: a Fedora VM, delivered by GitOps

The demo runs on bare-metal Kubernetes from metal-stack cloud, which matters: on a public cloud you need nested virtualisation, and on AWS a metal instance type. The demo repo (github.com/koksay/kubevirt-demo) covers both Flux and Argo CD; the talk uses Flux.

The flow is pleasingly boring. Commit the KubeVirt operator and custom resource manifests, let Flux reconcile, and watch virt-operator, virt-api, virt-controller and virt-handler come up. Then add a HelmRelease that points at a chart in the GitHub container registry, with values for memory, hostname, a Fedora container disk and cloud-init user data. The chart also generates SSH keys as a secret. Push, reconcile, and a virt-launcher pod appears in a new namespace with the VM running inside it.

Koray connects with `kubectl virt ssh` using the generated key, runs `uname -a` to show the VM's own kernel, then calls the Kubernetes API service from inside the VM to prove the point of the whole exercise.

"So the application you have running here, whatever that is, it can connect to other services inside your Kubernetes clusters so that your virtualized application can just connect to your containerized applications," Koray Oksay said at Conf42 Kube Native 2024.

You will need virtctl, or the `kubectl virt` plugin, to interact with the VMs.

## Where it goes next

The pair point to vendors building on KubeVirt, including Kubermatic, which can create Kubernetes clusters out of KubeVirt VMs running on a KubeVirt cluster. The closing argument is that you do not have to choose between VMs and containers while you modernise, and that consolidating both onto one platform is a migration strategy in itself.

## Who should watch

Platform teams carrying a VM estate next to a Kubernetes one, and anyone planning a lift-and-shift that cannot be fully containerised yet. The demo is a ready-made GitOps template for running VMs as code.

## Related Conf42 talks

- Yuriy Bezsonov on [multi-cluster Kubernetes with GitOps](https://www.conf42.com/Kube_Native_2024_Yuriy_Bezsonov_multicluster_kubernetes_gitops), also at Conf42 Kube Native 2024.
- Rajkumar Chindanuru on [legacy modernisation strategies](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies) at Conf42 Golang 2025.
- Gilbert Cabillic on [instant provisioning and hot migration in multicloud](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment) at Conf42 Cloud Native 2022.

[Watch Koray Oksay and Batuhan Apaydin's talk](https://www.conf42.com/Kube_Native_2024_Koray_Oksay_Batuhan_Apaydin_kubevirt_vms_kubernetes_workloads)

[Watch the talk on YouTube](https://youtu.be/XH96hrbCWqo).

## Watch the talk

[KubeVirt Alchemy: Transforming VMs into Kubernetes Workloads](https://www.conf42.com/Kube_Native_2024_Koray_Oksay_Batuhan_Apaydin_kubevirt_vms_kubernetes_workloads) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
