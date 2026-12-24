# Kubernetes, translated into vSphere for the VM admin

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kubernetes-translated-for-vsphere-admins

In short: Julia Furst Morgado (Veeam) at Conf42 Kube Native 2023 maps Kubernetes onto vSphere concepts, from kube-apiserver as vCenter to pods as VMs

Julia Furst Morgado, Global Technologist at Veeam, gave the virtualization crowd a Rosetta Stone at Conf42 Kube Native 2023: kube-apiserver and etcd are your vCenter and its database, kubectl is your vSphere Client and esxcli, a pod is roughly a VM, and a worker node is an ESXi host. Her point is that Kubernetes is compute, storage and networking, the same three things a vSphere admin already manages, behind a different API.

It is an introductory talk aimed squarely at people who know VMware well and Kubernetes not at all. If that describes you, or the colleague you keep trying to recruit to the platform team, this is the one to send.

## How did we get from racks to pods?

She traces four stages: physical servers with one application each, virtualization with a full guest OS per VM, cloud as VMs on demand, and containers that share the host kernel and carry only what the app needs. A slide makes the key point that none of these have gone away. The difference she draws is the useful one: a VM virtualises hardware to run many operating systems, while a container virtualises an operating system to run many workloads on one OS instance. That is why containers are light enough to pack many onto a single server or VM, which in most shops will itself be running on vSphere.

## What maps to what?

Her translation table, from the architecture section:

- **kube-apiserver + etcd** ≈ vCenter and its configuration database. The API server is the front end of the control plane; etcd is the distributed key-value store that holds the cluster's state.
- **kubectl** ≈ vSphere Client and esxcli.
- **Pod** ≈ VM, the unit that hosts workloads.
- **Worker node** ≈ ESXi server, running a container runtime (Docker, containerd, CRI-O), the kubelet as the node's agent, and kube-proxy forwarding traffic to pods the way a load balancer fronts VMs.
- **Scheduler** ≈ the placement decision you make when sizing a new VM in vSphere.
- **Pod YAML** ≈ creating a VM with PowerCLI: you declare the name, image, arguments and resources.
- **PersistentVolumeClaim** ≈ the VM's data disk, with the PersistentVolume behind it playing the datastore or NFS export.

The declarative model is the big mental shift. You don't start five instances, you tell Kubernetes you want five, and it keeps reconciling to that number when things break.

## Isn't Kubernetes only for stateless apps?

No, and she calls this out directly. "The biggest myth in the Kubernetes world, and even in the virtualization operations infrastructure world, is that Kubernetes is only for stateless applications," Julia Furst Morgado said at Conf42 Kube Native 2023.

A plain pod with attached storage keeps its data across restarts, but not its identity: it may come back with a new hostname. A StatefulSet gives each pod a stable, predictable identity, so in her three-node database example a terminated member comes back as itself and reattaches to the same storage. Deployments handle the stateless side, with ConfigMaps for settings, Secrets for credentials, and rolling updates without downtime.

## How does traffic get in, and who can talk to whom?

Services give a stable endpoint in front of pods that come and go, with ClusterIP, NodePort and LoadBalancer types; Ingress routes HTTP paths such as domain.com/gallery and domain.com/basket to different services. Her WordPress example contrasts one monolithic VM with separate pods per component that scale independently. Network policies control pod traffic at OSI layers 3 and 4, and the default, if a namespace has none, is that all ingress and egress is allowed, which is worth knowing before an auditor points it out.

## Who should watch?

vSphere admins being asked to support Kubernetes, and platform engineers who need a shared vocabulary with the infrastructure team. Kubernetes regulars can skip it. She closes by saying hybrid estates running both VMs and Kubernetes are the likely future and mentions Kasten by Veeam for migration and data management, briefly.

## Related Conf42 talks

- Koray Oksay and Batuhan Apaydin on [running VMs as Kubernetes workloads with KubeVirt](https://www.conf42.com/Kube_Native_2024_Koray_Oksay_Batuhan_Apaydin_kubevirt_vms_kubernetes_workloads) at Conf42 Kube Native 2024.
- Mary Grygleski on [stateful microservices on Kubernetes with Open Liberty](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes) at Conf42 Cloud Native 2021.
- Megha Kadur on [becoming a DevOps engineer](https://www.conf42.com/Kube_Native_2022_Megha_Kadur_become_devops_engineer) at Conf42 Kube Native 2022.

[Watch Julia Furst Morgado's talk](https://www.conf42.com/Kube_Native_2023_Julia_Furst_Morgado_kubernetes_virtualization_admin)

[Watch the talk on YouTube](https://youtu.be/KsJcjfU5NTc).

## Watch the talk

[Kubernetes for the Virtualization Admin](https://www.conf42.com/Kube_Native_2023_Julia_Furst_Morgado_kubernetes_virtualization_admin) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
