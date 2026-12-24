# Kubernetes DR is easy until ExternalDNS and cert-manager meet a second cluster

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/kubernetes-dr-breaks-on-self-service

In short: Lev Andelman (TeraSky) at Conf42 Platform Engineering 2024 on why self-service DNS and certificates make Kubernetes disaster recovery tricky

Search for Kubernetes disaster recovery and the recipe looks like a lullaby: two clusters in two regions, a DNS record in front, copy some data across. At Conf42 Platform Engineering 2024, Lev Andelman, CTO of the solution integrator TeraSky, shows where that recipe breaks: the moment developers get self-service DNS and certificates through ExternalDNS and cert-manager, the second cluster starts fighting the first one.

His verdict from years of DR work with startups and large enterprises: "nothing is simple in doing a DR for Kubernetes and it's actually pretty tricky," Lev Andelman said at Conf42 Platform Engineering 2024.

## Why did DR get harder?

Because Kubernetes moved infrastructure into developers' hands. In the old world one infrastructure person created servers, disks and load balancers, configured DNS and issued certificates, and that same person knew exactly what a failover required. Now a developer gets a load balancer from an Ingress, a disk from a PV and PVC, and a certificate from an annotation. Convenient, and nobody holds the whole failover picture any more.

His stage for the talk: two AWS regions, one EKS cluster in each. He deliberately skips the RTO and RPO philosophy; you decide what those mean for you.

## The easy cases really are easy

A stateless deployment with no inbound traffic: apply the same YAML to both regions, run it active-active or deploy on demand. Add inbound traffic with manual DNS and it is still fine: a service, an Ingress, and a CNAME or weighted DNS record you flip in an emergency.

Persistent volumes are the part every search result covers. Velero backs a cluster up to object storage and restores it into another. Portworx runs continuously, shipping data through object storage to a second cluster that keeps restoring it, and gives you commands to fail the workload over. The data, in other words, is a solved problem with tooling. That is not where his customers get hurt.

## Problem one: ExternalDNS fights over the record

With ExternalDNS installed, an Ingress creates its own A record in Route 53, and cert-manager reads the TLS block and fetches a Let's Encrypt certificate into a secret. Great self-service. Andelman's line on it: "Great power comes great responsibility, as we know."

Deploy the same Ingress in both clusters and ExternalDNS in each one claims the same record. His fix is three hostnames:

- a **primary** Ingress in cluster one and a **dr** Ingress in cluster two, each letting ExternalDNS create its own record automatically;
- a **main** hostname, the one customers use, served by an Ingress in each cluster whose ExternalDNS hostname annotation is set to empty, so it never touches Route 53;
- a CNAME for main that you own by hand, pointing at primary or dr, with a very short TTL so a failover moves traffic quickly.

Without the main Ingress, the CNAME would deliver requests with a Host header no Ingress listens for, and nobody answers.

## Problem two: the certificate doesn't match the name

Customers hit main, but cert-manager issued certificates for primary and dr. Andelman's trick: put several hosts in the TLS section of the primary (or dr) Ingress so cert-manager issues one certificate with both names as subject alternative names, then have the main Ingress reuse that same secret instead of requesting its own. The browser sees a certificate that matches, and only one Ingress per cluster talks to Let's Encrypt. The end state: self-service DNS, self-service certificates, and a failover you control with one record.

## What do teams forget?

His closing list is the practical part, in his words a true Pandora box:

- Not everything should be replicated. You cannot copy the same Ingress into both clusters once ExternalDNS and cert-manager are in play, and restored resources often need their labels adjusted.
- Dependencies outside the cluster fail too: the manifest repository holding your YAML and Helm charts, the image registry, monitoring, CI/CD and authentication all have to be reachable from the second site.
- Teams fixate on copying data and ignore connectivity, which is usually what breaks.
- Drill the DR plan and run chaos experiments against it, or you are trusting a diagram.

## Who should watch

Platform engineers running EKS (or any multi-cluster Kubernetes) with ExternalDNS and cert-manager who have a DR requirement on paper. It is short, YAML-level and aimed at intermediate Kubernetes users, as the abstract promises.

## Related Conf42 talks

- Ilya Kaznacheev on [the many layers of availability](https://www.conf42.com/Platform_Engineering_2024_Ilya_Kaznacheev_availability_layers), also at Conf42 Platform Engineering 2024.
- Kyle Shelton on [disaster recovery preparedness using chaos engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.
- Ana Van Straaten on [preparing for disaster by going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region) at Conf42 Cloud Native 2022.

[Watch Lev Andelman's talk](https://www.conf42.com/Platform_Engineering_2024_Lev_Andelman_clusters_disaster_kubernetes)

[Watch the talk on YouTube](https://youtu.be/5UdIn9EiyAQ).

## Watch the talk

[When Clusters Collide: The Misadventures of Disaster Recovery in Kubernetes](https://www.conf42.com/Platform_Engineering_2024_Lev_Andelman_clusters_disaster_kubernetes) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
