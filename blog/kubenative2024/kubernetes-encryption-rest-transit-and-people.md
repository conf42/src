# Kubernetes data security is encryption plus the person on the train

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/kubenative2024/kubernetes-encryption-rest-transit-and-people

In short: Victor Onyenagubom (Teesside University) at Conf42 Kube Native 2024 on encrypting Kubernetes data at rest and in transit, and training the humans around it

Most Kubernetes security checklists stop at the cluster boundary. At Conf42 Kube Native 2024, Victor Onyenagubom, Lecturer in Cybersecurity at Teesside University, walks the layers of data protection in Kubernetes, from disk encryption up through mutual TLS between pods, and then past the cluster to the part teams skip: the employees who can leak it all on a bus.

It is an introductory, conceptual talk, a good first map of the territory for developers who have just been handed responsibility for a cluster's data. There is no demo and no YAML.

## Why does Kubernetes data security deserve its own talk?

Victor's case is the cost of getting it wrong: financial loss from a breach, downtime, broken customer trust, and legal exposure under data privacy laws that differ from continent to continent. Organisations that store personal or customer data in a cluster without adequate technical measures can be fined. And clusters increasingly do hold sensitive data, from API keys and database credentials to customer records.

## Pick your encryption before you pick your tools

He starts with the three families. Symmetric encryption uses one key to encrypt and decrypt, which makes it fast. Asymmetric encryption uses a key pair and is more secure but slower. Homomorphic encryption lets you compute on data without decrypting it first, which is the interesting one for privacy-sensitive processing.

## Data at rest is three layers deep

For stored data Victor stacks three protections. Disk encryption covers the case where physical security fails and someone walks off with, or gets access to, the disk. File system encryption means that even with the disk in hand, the files are unreadable. Encryption in the storage layer covers databases, API keys and other stored secrets. Around that sit secrets management tools for credentials, encrypted volumes, and the storage services of the major cloud providers.

## Data in transit: TLS, then mutual TLS, then walls

Pods and services talking to each other are exposed to eavesdropping, man-in-the-middle attacks and interception. TLS encrypts that traffic. Mutual TLS goes a step further: both client and server present certificates, which is where zero trust starts, treating all traffic as untrusted until it authenticates.

Network segmentation is the third layer. Split the system into front end, back end and database, allow only the front end to talk to the back end and only the back end to talk to the database, and an attack on one segment does not take everything down.

## The cluster is only as safe as the people with access

His five fortification steps are least-privilege access control with regular audits of who can reach what, strong passwords and multi-factor authentication, prompt patching, security monitoring with tools such as StackRox, Clair and Anchore, and security training. The last one gets the most passion.

"Most organizations are guilty of Only having technical security measures, but ignoring the human security factor of actually training their employees around human security," Victor Onyenagubom said at Conf42 Kube Native 2024.

His examples are refreshingly concrete: don't post details about your Kubernetes setup on social media, shred sensitive documents, and when working remotely, check who is reading over your shoulder on the train. His closing point is that data security in Kubernetes is never finished; it is a process you keep adapting.

## Who should watch

Developers and students new to Kubernetes security who want the vocabulary and the layers in one sitting. Seasoned platform security engineers will know the material, but may want to borrow the framing for their next internal training.

## Related Conf42 talks

- Aleksandra Drobnjak on [zero trust and encryption](https://www.conf42.com/Cloud_Native_2026_Aleksandra_Drobnjak_security_zerotrust_encryption) at Conf42 Cloud Native 2026.
- Sam Gabrail on [secrets management with GitOps, Argo CD and HashiCorp Vault](https://www.conf42.com/DevSecOps_2023_Sam_Gabrail_secrets_management_gitops_argocd_hashicorp_vault_injector) at Conf42 DevSecOps 2023.
- Atif Siddiqui on [network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.

[Watch Victor Onyenagubom's talk](https://www.conf42.com/Kube_Native_2024_Victor_Onyenagubom_data_security_encryption_kubernetes)

[Watch the talk on YouTube](https://youtu.be/5AkZBFEsAnI).

## Watch the talk

[Encrypting Your Way to Safety: Data Security in Kubernetes](https://www.conf42.com/Kube_Native_2024_Victor_Onyenagubom_data_security_encryption_kubernetes) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
