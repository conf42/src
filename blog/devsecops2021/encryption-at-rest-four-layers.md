# Encrypt data at rest high in the stack or accept a bigger attack surface

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/encryption-at-rest-four-layers

In short: Senthil Raja Chermapandian (Ericsson) at Conf42 DevSecOps 2021 on four layers for encrypting data at rest and what each one costs you

Where you encrypt matters as much as whether you encrypt. At Conf42 DevSecOps 2021, Senthil Raja Chermapandian, Principal Software Engineer at Ericsson, slices a cloud-native application into four layers (microservice, database, volume, disk) and shows that each place you can encrypt data at rest trades attack surface against effort. The higher in the stack the encryption happens, the less an attacker can read; the lower it happens, the easier it is to switch on.

He builds cloud-native AI/ML platforms at Ericsson, the kind that chew through batch and streaming data at scale, so the question of where that data sits encrypted is a day-job one. He also maintains kube-fledged, an open source project for caching container images on Kubernetes worker nodes. The talk is a compact, vendor-neutral map rather than a tool demo.

## What are the four layers?

The model is simple. At the top is the microservice holding the business logic. Under it is the database that stores the state. Under that is the volume the database writes files to, carved from a physical or virtual disk. At the bottom is the disk itself. Data can be encrypted at any one of those points, and everything above that point handles plain text.

## Encrypting in the microservice: least exposed, most work

When the application encrypts before writing, the data travels through every lower layer already encrypted. That gives the smallest attack surface of the four patterns. The bill comes in three parts. The database can no longer sort or search the data, because it only sees ciphertext. Retrofitting existing applications that already talk to a database is expensive. And key management becomes the application's job: it has to track which key encrypted which piece of data, even if it delegates storage of the keys to an external key management service.

Senthil Raja Chermapandian said at Conf42 DevSecOps 2021: "at the very first layer itself where the data is generated, the data is getting encrypted and as the data cases through the underneath layers it passes in an encrypted fashion, which means the attack surface in this case is the least."

## Letting the database do it: plug and play, with a catch

Database-level encryption needs no application rewrite and no changes to storage or infrastructure, which makes it close to plug and play if your database supports it. The catches are specific. Most implementations require running the database containers in privileged mode, which many organisations' security rules forbid in production. Most wrap dm-crypt under the hood. Support in open source databases is limited, so this route often means commercial plugins or enterprise licences. And performance on encrypted data varies a lot between engines, so test before you commit.

## Volume-level encryption: the cloud default

This is the pattern you meet most in public clouds, where volume services encrypt natively and some providers let you bring your own keys. Many third-party storage providers support it too, and so do open source options. On Kubernetes the gotcha is the CSI layer: not every CSI plugin exposes the full encryption feature set of the storage behind it, so check what your provisioner supports per volume or per storage class, or be prepared to write your own plugin. The bigger limitation is control. If your software ships into environments you don't run, it can't assume the volumes it gets will be encrypted.

## Disk-level encryption: simplest, and the widest open door

Kernel modules intercept writes and encrypt at the disk. It is mature, well tooled, and LUKS gives you a standard Linux format, which keeps things portable. But it needs control over infrastructure that application teams often don't have, and it has the highest attack surface: the microservice, database and volume layers all handle plain text, so an attacker who gets into any of them reads everything. It protects you against someone walking off with a disk, and not much more.

## Who should watch

Platform and application engineers deciding where encryption at rest belongs in a Kubernetes or cloud stack, and anyone who has ticked the encrypted-at-rest box on a compliance form without asking which layer did the ticking. It's an overview: no benchmarks, no code, but a clean framework for the design conversation.

## Related Conf42 talks

- Victor Onyenagubom on [data security and encryption in Kubernetes](https://www.conf42.com/Kube_Native_2024_Victor_Onyenagubom_data_security_encryption_kubernetes) at Conf42 Kube Native 2024.
- Trista Pan on [dynamic data masking and encryption for MySQL and PostgreSQL](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql).
- Michael Levan on [Kubernetes secret management with Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault).

[Watch Senthil Raja Chermapandian's talk](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps)

[Watch the talk on YouTube](https://youtu.be/eC39cVFlbVk).

## Watch the talk

[Patterns for Encrypting Data at Rest in Cloud-native Applications](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
