# 63 Raspberry Pis, one Postgres cluster, and a 300 Mbps bottleneck

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/raspberry-pi-postgres-cluster-hard-way

In short: Guillermo Ruiz (AWS) at Conf42 Internet of Things (IoT) 2024 on building a 63-node Raspberry Pi K3s and StackGres cluster, and what broke on the way

What happens when you run sharded PostgreSQL on 63 borrowed Raspberry Pi 3B boards in a Pelican case? At Conf42 Internet of Things (IoT) 2024, Guillermo Ruiz, Senior Developer Advocate at AWS, tells the story of an eight-month side project with the team behind StackGres: K3s, network boot, Citus sharding and a home-made metrics pipeline, all squeezed through one shared 300 Mbps link. The takeaway is refreshingly honest. The Postgres part was the easy bit; power, network and observability were where the weeks went.

It is the most hands-on talk of the event, and the one to watch if you have ever thought a Pi cluster would be a cheap weekend.

## What went into the case?

The hardware was a friends-and-favours effort: Raspberry Pi 3B boards lent by OnGres and others, UniFi switches and a gateway, two 40-port USB chargers (so a hard ceiling of 80 Pis), fans, and a borrowed Prusa 3D printer that produced more than 84 pieces for the bays and the fan mounts. The final build has three rows of 21 Pis cooled by 15 fans: 63 nodes, quad-core ARM at 1.2 GHz each, roughly 250 cores and 63 GB of RAM in total.

The software stack is Ubuntu 24.04, K3s for lightweight Kubernetes, StackGres for Postgres on Kubernetes, and PXE boot instead of SD cards. "We run out of money, so we couldn't have SD cards for every single Raspberry Pi in the cluster," Guillermo Ruiz said at Conf42 Internet of Things (IoT) 2024.

## Network boot is a lesson in naming things

Two 48-port switches carry the cluster. Each Pi's name matches its switch port and the last octet of its static IP (172.16.5.105 is the bottom switch, port 5), which turns troubleshooting into reading a label. Infrastructure sits at the end of the switch, partly from old scar tissue: Ruiz recalls a Cisco design with the reset button by port 1, so plugging in a cable could reboot the switch. His better advice is to learn how many ASICs your switch has and spread the heavy talkers across them.

The PXE flow is DHCP for a fixed address, TFTP for the bootloader, NFS for the OS image, with overlay file systems so 63 nodes share one image but keep their writes separate. Older Pis need network boot enabled by hand, 63 times. The PXE script they started from targets Raspberry Pi OS, so on Ubuntu they fell back to the legacy Debian-based image and patched the script to run non-interactively. MAC addresses came from the switch's MAC table; serial numbers came from grepping and awking the dnsmasq logs.

## StackGres was the easy part

The surprise is where the pain wasn't. Deploying Postgres with Citus sharding by hand would take about two weeks, he estimates, and automating it with Ansible about two months; with StackGres it is 20 to 30 lines of YAML and a Helm chart. The demo shows the Patroni topology: 20 workers, each with its own replica.

Everything around it fought back. K3s needed cgroups enabled, and etcd ran as a single external instance on the NAS (he flags the missing redundancy). A Pi 3B+ has around 910 MB of usable memory, so the control plane and the NAS moved to two AMD64 desktops. Nodes flapped from out-of-memory errors, storage disconnects and congestion; one root cause was a faulty USB charger. Envoy had to be recompiled for ARM (now public in StackGres), Cilium failed, and the iSCSI targets moved from TGT to LIO. That took about a month and a half of trial and error.

## Can 63 Pis report their own metrics?

Not the usual way. There was no room for Prometheus node exporters, and sending metrics from every node straight to AWS cost bandwidth and money. The workaround: a small Python script using psutil collects CPU, memory, disk and network, gzips them and posts them to a gateway every 120 seconds; the gateway aggregates every five minutes and pushes to Amazon CloudWatch through boto3, with Grafana on top.

It still didn't hold up. Frequent transmission from 63 nodes saturated the shared link, compression cost more CPU than it saved, and the single gateway became a bottleneck with gaps in the data. Ruiz's verdict is that classic exporters don't scale on 3B+ boards, and newer Pis would fare better.

## Who should watch

Anyone planning an ARM or edge Kubernetes cluster, Postgres-on-Kubernetes users curious about StackGres and Citus, and homelabbers who want to know where the hours will really go. Next on the team's list: other Linux distributions, newer boards such as the Orange Pi, a real application on top, and a chatbot trained on the cluster's own errors for StackGres incident support.

## Related Conf42 talks

- Chris Engelbert (simplyblock) on [PostgreSQL on Kubernetes: dos and don'ts](https://www.conf42.com/Internet_of_Things_IoT_2024_Chris_Engelbert_kubernetes_postgresql_cluster).
- MK Sirajuddin (Five9) on [containers and Kubernetes for IoT](https://www.conf42.com/Internet_of_Things_IoT_2024_MK_Sirajuddin_kubernetes_container), the theory behind this build.
- Javier Ramirez (QuestDB) on [the Type III database architecture](https://www.conf42.com/Internet_of_Things_IoT_2024_Javier_Ramirez_database_architecture_traditional) for time-series data.

[Watch Guillermo Ruiz's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql)

## Watch the talk

[Building the Largest Raspberry Pi Kubernetes PostgreSQL Cluster](https://www.conf42.com/Internet_of_Things_IoT_2024_Guillermo_Ruiz_raspberrypi_kubernetes_postgresql) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
