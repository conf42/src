# Tinkerbell provisions bare metal with Docker containers and a YAML template

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/tinkerbell-bare-metal-workflows

In short: Aman Parauliya (InfraCloud) at Conf42 Site Reliability Engineering 2020 on how Tinkerbell turns bare metal provisioning into templated workflows

Provisioning a rack of servers can look a lot like running a CI pipeline: a template of steps, each step a Docker container. At Conf42 Site Reliability Engineering 2020, [Aman Parauliya](https://www.conf42.com/Site_Reliability_Engineering_2020_Aman_Parauliya_tinkerbell_provisionning_engine), Senior Software Engineer at InfraCloud and a core contributor to Tinkerbell, the open-source bare metal provisioning engine started by the Packet team, explained how it works and ran a workflow live.

The first third is a primer on bare metal; the rest is Tinkerbell's architecture and a CLI demo, rough edges included.

## Why bare metal at all?

Parauliya's two pictures of bare metal are a data center rack and a Raspberry Pi, and Tinkerbell aims to cover both. A server needs network interfaces with IPMI support, storage (with RAID if you want to survive disk loss) and a boot environment that supports iPXE for network boot. Network booting means PXE or iPXE, DHCP for addresses, TFTP for the initial file system, and NFS when the hardware has no storage of its own, like a Pi whose microSD card just died.

The reasons to stay on metal: existing data centers companies want to use, data security for things like bank account balances, lower latency, and consistent, predictable performance, because on your own hardware you know exactly what adding RAM will do.

The price is complexity. "Increase of control comes with the increase of complexity," Aman Parauliya said at Conf42 Site Reliability Engineering 2020. Hundreds of servers, Intel x86 and Arm64 CPUs, half the fleet on CentOS and half on Ubuntu.

## What are Tinkerbell's moving parts?

A provisioner machine runs the control plane, every service in Docker containers:

- **Tink**: the workflow engine, as tink-server, tink-cli for operators, and tink-worker on the machine being provisioned.
- **Boots**: DHCP and TFTP.
- **Hegel**: serves each machine's metadata.
- **OSIE**: not a service but the set of files for the network-booted install environment, a minimal Alpine.
- **PBnJ**: power and boot control, such as switching a machine to boot from iPXE.
- **Postgres** for hardware, template and workflow data and events, a **private Docker registry** holding the tink-worker image and every action image, and Nginx serving the boot files.

## How does a workflow come together?

Three objects. Hardware data is JSON per machine: a unique ID, at least one DHCP interface with a MAC address, hostname, architecture, the IP it should get, and netboot flags allowing PXE and workflows. UEFI was no longer required at the time of the talk.

A template is YAML with a version, a name, a global timeout, and tasks made of actions. Each action names an image from the private registry and can have its own timeout; a disk wipe that doesn't finish in 90 seconds fails the workflow. A typical OS install runs disk wipe, disk partition, install the root file system, then install GRUB, so the CentOS and Ubuntu templates differ only in the last image. Volumes and environment variables, like a mirror host, can be set per task or per action.

A workflow binds a template to a machine: `tink workflow create` takes the template ID and maps the template's device key to a MAC address. The worker only receives the workflow when a request arrives from that MAC.

## Does the demo work?

Eventually, which is the honest version of a live demo. The provisioner runs in a Vagrant VirtualBox VM. Parauliya pushes a third hardware record and shows that pushing the same ID again overwrites it. He creates a second template, a hello world action named server partitioning with a 600-second global timeout, and a workflow at 0% and pending.

The first worker boots over iPXE, gets an IP and the OSIE files, then errors because of the tink-worker image. He tags and pushes the latest tink-worker into the local registry, destroys the worker and boots it again. The workflow goes to 100%, state success, and the worker's log shows the action image pulled from the private registry rather than Docker Hub, each action in its own container, printing hello from Docker.

## Who should watch

Infrastructure engineers who own physical fleets or edge devices and want provisioning in version control. If you only know cloud VMs, the bare metal primer is a useful refresher on what PXE and TFTP do. Docs and setup guides are on tinkerbell.org and the GitHub organisation, plus community projects such as Alex Ellis's tinkerbot.

## Related Conf42 talks

- Bharath Nallapeta on [cluster provisioning at scale](https://www.conf42.com/Cloud_Native_2025_Bharath_Nallapeta_cluster_provisioning_scale).
- Gilbert Cabillic on [instant provisioning and hot migration across clouds](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment).
- Stephane Jourdan on [infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift).

[Watch Aman Parauliya's talk](https://www.conf42.com/Site_Reliability_Engineering_2020_Aman_Parauliya_tinkerbell_provisionning_engine)

[Watch the talk on YouTube](https://youtu.be/tMow4OAWkwY).

## Watch the talk

[Tinkerbell: An Automated Bare Metal Provisioning Engine](https://www.conf42.com/Site_Reliability_Engineering_2020_Aman_Parauliya_tinkerbell_provisionning_engine) at Conf42 Site Reliability Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
