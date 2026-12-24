# A routing and switching refresher for whoever gets the network page

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/routing-switching-primer-for-incident-responders

In short: Ravi Theja Kambhampati (Texas A&M University) at Conf42 Incident Management 2024 on the L2/L3 basics, VLANs, STP, OSPF and BGP, behind resilient networks

When an incident turns out to be the network, the person holding the pager often knows Kubernetes far better than spanning tree. Ravi Theja Kambhampati, Engineering Manager at Texas A&M University, aimed his Conf42 Incident Management 2024 talk squarely at that gap: a compact tour of Layer 2 switching, Layer 3 routing, the protocols that hold both together and the design features (QoS, IPsec, route redistribution) that keep a network up and scaling.

Set your expectations: this is a 101. There are no outage stories, packet captures or troubleshooting walkthroughs. It is a clean refresher of vocabulary and concepts, which is exactly what you want before you try to read a network engineer's incident notes.

## Why should incident responders care about L2 versus L3?

Because they fail differently. Switching works at Layer 2 of the OSI model and moves frames inside a LAN by MAC address; routing works at Layer 3 and moves packets between networks by IP address. "Understanding these concepts is really crucial for incident management where quick troubleshooting and scalability are often required," Ravi Theja Kambhampati said at Conf42 Incident Management 2024. Knowing which layer a symptom lives on is half the diagnosis.

## What keeps a LAN from drowning in its own traffic?

He covers four switching building blocks:

- **MAC learning and forwarding.** Switches keep a MAC address table so frames go only to the port that needs them, instead of everywhere.
- **VLANs.** One physical network split into logical ones, by department or function. Each VLAN is its own broadcast domain, so broadcasts stay local, which cuts the risk of a broadcast storm and helps security.
- **Trunking.** A single link carries many VLANs, tagged according to IEEE 802.1Q, so you do not need a cable per VLAN.
- **Spanning Tree Protocol.** Redundant links are good for resilience and terrible if frames loop forever. STP blocks the loops so the redundancy does not take the network down.

## Which routing protocol does what?

The routing half is a short comparison of four names you will meet in any network postmortem:

- **OSPF** (Open Shortest Path First): a link-state protocol for large enterprise and service provider networks, with fast convergence and good scalability.
- **EIGRP**: Cisco's protocol, known for quick convergence and efficient use of bandwidth.
- **BGP**: routes between autonomous systems. "BGP is a backbone of the internet," as he put it. It is highly scalable, supports policy-based routing, and needs careful configuration.
- **MPLS**: not a routing protocol but a label-based forwarding technique that service providers use for traffic engineering and VPN services.

Choosing among them is about strengths and weaknesses, not fashion, and he leaves it at that level.

## What turns a working network into a resilient one?

Three design concepts. Route redistribution lets OSPF, EIGRP and BGP share routes so mixed environments stay connected, with the warning that it needs planning to avoid routing loops. Quality of Service prioritises voice, video and critical applications over traffic that can wait, which matters most when links are congested in the middle of an incident. IPsec encrypts at the network layer and builds the tunnels behind most VPNs.

He maps all of this to enterprise networks in finance, retail and manufacturing, 5G in telecoms, hybrid cloud and SD-WAN, and IoT and edge, then ends on what is coming: software-defined networking, network function virtualisation and intent-based networking automating much of what is configured by hand today.

## Who should watch

SREs, platform engineers and incident commanders who need the network vocabulary and a mental model of where L2 ends and L3 begins. Network engineers already fluent in OSPF areas and BGP communities will not find anything new.

## Related Conf42 talks

- Maksim Kupriianov on [what to know before network incidents strike](https://www.conf42.com/Incident_Management_2024_Maksim_Kupriianov_solving_network_incidents) at the same event, the practical sequel to this one.
- Tammy Bryant Butow on [breaking the network](https://www.conf42.com/Chaos_Engineering_2021_Tammy_Bryant_Butow_breaking_network) at Conf42 Chaos Engineering 2021.
- Sunil Govindankutty on [network resilience experiments](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments) at Conf42 Chaos Engineering 2025.

[Watch Ravi Theja Kambhampati's talk](https://www.conf42.com/Incident_Management_2024_Ravi_Theja_Kambhampati_38_network_resilience_scalability)

[Watch the talk on YouTube](https://youtu.be/rqug0pLPw0Q).

## Watch the talk

[Mastering Network Resilience and Scalability: Routing & Switching Foundations for Incident Management](https://www.conf42.com/Incident_Management_2024_Ravi_Theja_Kambhampati_38_network_resilience_scalability) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
