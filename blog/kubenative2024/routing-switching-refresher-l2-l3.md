# Below every Kubernetes network sits a VLAN, a spanning tree and BGP

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/routing-switching-refresher-l2-l3

In short: Ravi Theja Kambhampati (Reailize, a B-Yond company) at Conf42 Kube Native 2024 on Layer 2 and Layer 3 basics for resilient, scalable networks

Your pods talk over a CNI, your CNI talks over somebody's switches, and those switches still run on ideas from decades ago. At Conf42 Kube Native 2024, Ravi Theja Kambhampati, Engineering Manager at Reailize, a B-Yond company, gives a guided tour of the routing and switching foundations underneath: Layer 2 segmentation, Layer 3 routing, how the two work together, and the security and automation layered on top.

This is a fundamentals talk, and it says so in its title. There are no configs, packet captures or numbers. What it offers is a clean, ordered refresher, useful for platform and cloud engineers who grew up on VPCs and never had to touch a physical switch.

## Layer 2: keep traffic local, and keep it from looping

Kambhampati starts at Layer 2 of the OSI model, which handles transmission within a network segment. VLANs segment a network logically rather than physically, so accounting and HR can share the same hardware while their traffic stays apart. That segmentation improves security by isolating sensitive data and improves performance by cutting unnecessary traffic. Trunking lets multiple VLANs share one physical link while keeping their boundaries.

The Spanning Tree Protocol gets the drama it deserves: in a large network, a loop lets frames circulate endlessly and clog everything. STP prevents loops while keeping a primary path and a backup, so the redundancy you cabled in does not turn into a broadcast storm.

## Layer 3: OSPF inside, BGP between, MPLS for speed

Routing is where traffic crosses networks. OSPF is the dynamic protocol that keeps recalculating the best path and scales well inside large enterprises. BGP routes between autonomous systems run by different organisations. "Think of BGP as a backbone of the internet," Ravi Theja Kambhampati said at Conf42 Kube Native 2024. MPLS forwards on short labels instead of long network addresses, which speeds things up in high-traffic networks.

## Why the two layers only make sense together

The central point is synergy. VLANs at Layer 2 give isolation; routing at Layer 3 connects the isolated segments so marketing, finance and HR can exchange what they must without exposing everything else. Done properly, the integration reduces latency and maximises throughput by avoiding unnecessary hops. Anyone who has designed Kubernetes namespaces plus network policies will recognise the same balancing act between segmentation and connectivity, one layer down.

## Redistribution, QoS and the security layer

Three advanced concepts follow. Route redistribution lets several routing protocols coexist in one network by sharing route information. Quality of service prioritises traffic, for example the audio and video of a call over a background download, so performance holds up under congestion. And security: ACLs filter on IP address, protocol or port, such as letting only the finance team reach a financial database, while IPsec authenticates and encrypts each IP packet, typically for VPNs connecting remote staff to the corporate network.

## Where it is heading: automation, ML and zero trust

The closing section looks forward. Manual configuration and monitoring stop being feasible at scale, so automation applies consistent configuration across many devices at once and can apply pre-configured fixes when monitoring spots a known problem. Machine learning adds predictive analysis from historical data and anomaly detection that can flag a breach or a malfunction. On security, he describes the shift to zero trust, where every user, device and data flow is authenticated, authorised and continuously validated, with threats assumed to come from inside as well as outside. The industry examples are short sketches: high-availability networks in financial services, BGP in 5G telecom networks, and IoT connectivity for smart cities.

## Who should watch

Cloud and platform engineers who want the vocabulary to talk to their network team, students preparing for networking fundamentals, and developers curious what actually happens below the overlay. Network engineers will know every slide; for them, the Kubernetes networking talks below go further.

## Related Conf42 talks

- Abdul Karim Memon on [Kubernetes networking](https://www.conf42.com/DevSecOps_2024_Abdul_Karim_Memon_kubernetes_networking) at Conf42 DevSecOps 2024.
- Pranshu Srivastava on [Cilium and eBPF networking](https://www.conf42.com/Golang_2025_Pranshu_Srivastava_cilium_ebpf_networking) at Conf42 Golang 2025.
- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.

[Watch Ravi Theja Kambhampati's talk](https://www.conf42.com/Kube_Native_2024_Ravi_Theja_Kambhampati_routing_switching_network_infrastructures)

[Watch the talk on YouTube](https://youtu.be/cJjYo2CR0jg).

## Watch the talk

[Foundations of Routing and Switching: Designing Resilient and Scalable Network Infrastructures for the Digital Age](https://www.conf42.com/Kube_Native_2024_Ravi_Theja_Kambhampati_routing_switching_network_infrastructures) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
