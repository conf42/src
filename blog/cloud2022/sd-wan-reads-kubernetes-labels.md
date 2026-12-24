# Let your SD-WAN read Kubernetes labels, then scale bandwidth with replicas

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/sd-wan-reads-kubernetes-labels

In short: Alberto Rodriguez-Natal (Cisco) at Conf42 Cloud Native 2022 on CN-WAN, which maps Kubernetes service metadata to per-microservice SD-WAN policies

Your SD-WAN probably terminates right in front of a Kubernetes cluster and has no idea what is behind it. At Conf42 Cloud Native 2022, Alberto Rodriguez-Natal, Tech Lead in Cisco's enterprise networking CTO team, showed how to change that: harvest labels and annotations from Kubernetes services and turn them into per-microservice SD-WAN policies, and even scale WAN bandwidth up and down with the replica count.

It is a networking talk for cloud native people, and a cloud native talk for networking people, with Cisco's open source Cloud Native SD-WAN (CN-WAN) project as the worked example.

## What problem is SD-WAN solving here?

A WAN connects geographically spread locations: branches, headquarters, the cloud, remote workers, IoT devices. SD-WAN builds that network in a software-defined way, connecting any location over whatever transport is available (internet, MPLS) with services such as security on top. The classic picture is two SD-WAN edges, one near the users and one near the application, and a controller that stitches a tunnel between them.

The catch is the application end. If it runs on Kubernetes, it is not one monolith but a collection of services, and a voice stream, a chat service and a file transfer want very different treatment from the network. Rodriguez-Natal describes SD-WAN and Kubernetes as two systems deployed side by side that are agnostic to each other. Nothing says they have to stay that way.

## How CN-WAN wires the two together

The flow has two teams and a few components:

1. **DevOps deploys** a service as usual, exposed as a LoadBalancer, with labels and annotations in the YAML.
2. **The CN-WAN Operator** watches the cluster for exposed services, extracts that metadata and writes it into a service registry.
3. **The CN-WAN Reader** reads the registry.
4. **The CN-WAN Adapter**, specific to each SD-WAN vendor's API, passes the application information to the SD-WAN controller.
5. **NetOps** writes controller policies that match the metadata.

His example is a video conferencing app with four microservices: voice, video, slides and chat. NetOps defines policies per metadata value, for instance minimal latency and no drops for real-time traffic, lots of bandwidth for file transfer. When DevOps deploys a service tagged accordingly, the right flow lands on the right policy without a ticket going back and forth.

CN-WAN is one route. Some SD-WAN products are growing their own Kubernetes awareness; CN-WAN is for those that have none.

## Can the network autoscale like a deployment?

The second example moves from the overlay (edge to edge, over an underlay you don't control) to the underlay itself, using connectivity providers that expose APIs to the SD-WAN. Here CN-WAN reads one more thing from Kubernetes: the replica count.

"Kubernetes is very good to scale applications both horizontally and vertically. Why we cannot do the same on the network, right?" Alberto Rodriguez-Natal said at Conf42 Cloud Native 2022. As replicas grow, the bandwidth requested from the provider grows. As they shrink, the bandwidth shrinks too, which is where the cost saving comes from. Paying for WAN capacity that tracks your HPA is a pleasant thought for anyone who has signed a fixed bandwidth contract.

## What comes next?

His closing question is service mesh metadata: if SD-WAN can learn from Kubernetes services, it could learn from the mesh too. He says Cisco's team was working on it at the time and leaves it as an open direction rather than a demo.

## Who should watch

Network engineers whose WAN carries traffic to Kubernetes apps, and platform teams who want a say in how that traffic is treated. It is an architecture walkthrough with two clear examples, no live demo, and it is Cisco's own open source project on show.

## Related Conf42 talks

- Imran Abdul on [SD-WAN networking automation](https://www.conf42.com/DevOps_2026_Imran_Abdul_sdwan_networking_automation) at Conf42 DevOps 2026.
- Pranshu Srivastava on [Cilium and eBPF networking](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025.
- JJ Asghar on [using GitOps to wrangle clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects) at the same event.

[Watch Alberto Rodriguez-Natal's talk](https://www.conf42.com/Cloud_Native_2022_Alberto_RodriguezNatal_kubernetes_sd_wan)

[Watch the talk on YouTube](https://youtu.be/FoyTuv0VRIo).

## Watch the talk

[Kubernetes drives SD-WAN](https://www.conf42.com/Cloud_Native_2022_Alberto_RodriguezNatal_kubernetes_sd_wan) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
