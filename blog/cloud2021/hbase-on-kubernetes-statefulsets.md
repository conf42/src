# Moving HBase to Kubernetes meant fixing upgrades, leaders and DNS

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/hbase-on-kubernetes-statefulsets

In short: Dhiraj Hegde (Salesforce) at Conf42 Cloud Native 2021 on running HBase and HDFS on Kubernetes in public cloud, with a custom StatefulSet controller

Kubernetes grew up running stateless web servers behind a load balancer. HBase is the opposite: clients that need to know exactly which server holds which data, and cache that knowledge. At Conf42 Cloud Native 2021, [Dhiraj Hegde](https://www.conf42.com/Cloud_Native_2021_Dhiraj_Hegde_hbase_hdfs_kubernetes_public_cloud), Architect at Salesforce, explained how his team moved HBase and the Hadoop file system from bare metal into Kubernetes on public cloud, and the four places where Kubernetes needed help.

The scale behind it: Salesforce ran HBase on thousands of machines in its own data centers, with petabytes of data and billions of queries a day, managed in place with Puppet and Ambari.

## Why Kubernetes for a database?

Three reasons. **Immutability:** in-place installs on thousands of hosts leave some half-upgraded, and engineers fixing an incident edit configs by hand and forget. A container restarts from its image, so drift disappears. **Availability and elasticity:** pods move off failed hosts and scale up and down, which is the point of being in the cloud. **Consistency across clouds:** they started on AWS but expected Azure and GCP. Dhiraj Hegde said at Conf42 Cloud Native 2021: "Kubernetes is actually very opinionated." It dictates how compute, storage and network are managed, so deployment processes built for one cloud carry over to the others.

## StatefulSets get you most of the way

A StatefulSet gives each pod a stable name and DNS entry, and a persistent volume claim (a 1 TB SSD in his example) that follows the name. When a host dies, the pod comes back on another host with the same hostname and the same disk. The IP address, though, changes. Data servers and metadata servers each became a StatefulSet.

## Fix one, upgrades: a custom controller

The StatefulSet controller upgrades pods strictly from the highest ordinal down, one at a time. With hundreds of pods that each take around five minutes to boot and set up Kerberos keytabs, that is far too slow.

Kubernetes is extensible, so they wrote a custom controller that works alongside the stock one using the OnDelete update strategy. The custom controller decides which pods to delete next. The StatefulSet controller recreates them with the new spec. That gave them:

- **Batch upgrades**, deleting pods in groups instead of one by one.
- **Unhealthy pods first.** With a pod disruption budget of one and two pods already unhealthy, the default order would block forever, because replacing a healthy pod adds a third disruption. Replacing the broken pods first unblocks the rollout.
- **Leader last.** Kubernetes knows nothing about leader election, so a naive rollout can hit the leader again and again as it gets re-elected onto old pods. A sidecar in each pod publishes a leader label, and the controller upgrades the leader once, at the end.

## Fix two and three, DNS

Old Hadoop and HBase code grew up where IPs never changed. Dhiraj Hegde said at Conf42 Cloud Native 2021 that "there was a lot of bugs in this code base where it would resolve DNS hostname to IP address and cache that information for literally forever in its code." Data servers lost their metadata servers every time a metadata pod moved.

Rather than wait until every such bug was found, they put a Kubernetes service, a virtual load balancer with a static IP, in front of each metadata server pod, and fixed the bugs in parallel. Recreating the stateless pattern for just those servers bought them breathing room.

The second DNS problem is that clients usually live outside the cluster and use a global DNS, not the cluster's CoreDNS. The open-source ExternalDNS tool copies the records out, but it runs periodically, about once a minute. So a booting data server checks that its record is visible in global DNS before it declares itself ready for traffic.

## Fix four, surviving an availability zone

They spread pods across three availability zones with affinity and anti-affinity rules on zone labels. For the data, they reused Hadoop's rack topology: a script tells HDFS that each zone is a rack, so the three replicas of every block land in different zones. Metadata servers are spread the same way. Lose a whole zone to a power or network outage, and the software and its data keep serving.

## Who should watch

Anyone putting a mature stateful system, Cassandra, Kafka, ZooKeeper or HBase itself, onto Kubernetes. The problems are generic to software designed for static hosts, and the fixes are clear enough to reuse.

## Related Conf42 talks

- Mary Grygleski on [stateful microservices with Open Liberty on Kubernetes](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes), at the same event.
- Natalie Pistunovich on [a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database), also at Conf42 Cloud Native 2021.
- Stephen Atwell on [continuous delivery for stateful applications](https://www.conf42.com/Database_DevOps_2026_Stephen_Atwell_cd_stateful_applications) at Conf42 Database DevOps 2026.

[Watch Dhiraj Hegde's talk](https://www.conf42.com/Cloud_Native_2021_Dhiraj_Hegde_hbase_hdfs_kubernetes_public_cloud)

[Watch the talk on YouTube](https://youtu.be/T3_UMV6_tKw).

## Watch the talk

[Containing an Elephant: How we took HBase and HDFS from private data centers into Kubernetes and Public Cloud](https://www.conf42.com/Cloud_Native_2021_Dhiraj_Hegde_hbase_hdfs_kubernetes_public_cloud) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
