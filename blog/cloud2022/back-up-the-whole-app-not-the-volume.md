# Back up the whole Kubernetes app, not just the volume

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/back-up-the-whole-app-not-the-volume

In short: Michael Cade (Kasten by Veeam) at Conf42 Cloud Native 2022 on protecting and moving whole Kubernetes apps, including data that lives outside the cluster

Kubernetes gives you high availability and fault tolerance, but not backups and not disaster recovery. At Conf42 Cloud Native 2022, Michael Cade, Senior Global Technologist at Kasten by Veeam, made the case for protecting the whole application (deployments, services, ingress, config maps, secrets and persistent volumes together) and showed Kasten K10 moving a stateful app from GKE to EKS and backing up a database that lives outside the cluster in Amazon RDS.

## Why isn't Kubernetes enough on its own?

Cade's framing comes from years in data management across physical, virtual and cloud. None of those platforms has gone away, and none of them stops accidental deletion, malicious insiders, ransomware or a security breach. Containers versus VMs is the wrong argument; the data still has to live somewhere, and it still needs a copy you can restore. Cade said at Conf42 Cloud Native 2022: "No one really cares about the backup, you only really care about the restore, but you have to back up to be able to restore."

He separates three jobs that often get blurred: backup and restore, disaster recovery (fire, flood, the region that isn't there anymore), and application mobility, moving data to cut risk or cost or to use a service another cloud does better, or cloning it to put a copy to work.

## Demo one: Pacman moves clouds

His mission-critical application is Pacman: a Node.js front end and a MongoDB database holding the high scores on a persistent volume claim. After racking up a score, he switches to an EKS cluster where the Pacman namespace doesn't exist, and runs a K10 import policy that restores the whole application there.

The useful detail is transformation on restore. The source might use one storage class and a load balancer; the target can come up on a different storage tier with different settings, and the policy can be scheduled for recurring DR copies. Once restored in EKS, the deployments for Pacman and Mongo are there, and so are the high scores. For a real migration you'd also repoint DNS, which he flags as part of the process.

## Why does CSI matter here?

He takes a short detour through the storage stack: persistent volumes, claims, and the Container Storage Interface. CSI lets storage vendors ship drivers outside the Kubernetes release cycle, unlike the old in-tree provisioners, and volume snapshot classes give a fast recovery point. Fast, but not sufficient: he wants an export to object storage or another storage layer as well, not just a snapshot sitting next to production.

## Demo two: the database isn't in the cluster

Plenty of teams run the app in Kubernetes and the database somewhere else. His second demo is a GKE cluster whose app talks to a Postgres database in Amazon RDS, wired up through a config map for the connection and a secret for the credentials. A K10 policy, selected by namespace or labels, snapshots the RDS instance, exports it to S3, and can restore the dvdrental database into a stateful set on EKS.

The argument for doing it this way rather than with an RDS-only tool: a point solution protects the database and knows nothing about the front end, the other microservices, or the logs and metrics that make up the application. He'd rather recover an application as an application.

## Stateless is a myth (sometimes)

Cade also pushes back on the idea that only stateful workloads need protecting. Stateless apps still have logs and configuration worth keeping, and with 100 or 200 namespaces you may have the source code but not know which version was running where. Load balancer and IP settings matter during a cross-region recovery too. He sums up the Kubernetes situation with a line that stuck: there's no shining green button that makes backups unnecessary.

## Who should watch

Platform teams running databases on Kubernetes, or Kubernetes apps backed by managed databases, who haven't yet rehearsed a restore into another cluster. It's a vendor talk built on K10 demos; he mentions the open source Kanister project for the data-service side and says the whole-application approach applies whatever tool you use.

## Related Conf42 talks

- Daniil Fedotov on [cloud-native data protection for an organization](https://www.conf42.com/Kube_Native_2024_Daniil_Fedotov_cloud_native_data_protection_organization) at Conf42 Kube Native 2024.
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.
- Mary Grygleski on [stateful microservices with Open Liberty on Kubernetes](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes) at Conf42 Cloud Native 2021.

[Watch Michael Cade's talk](https://www.conf42.com/Cloud_Native_2022_Michael_Cade_all_about_the_data)

[Watch the talk on YouTube](https://youtu.be/vA5KtImbLkw).

## Watch the talk

[It's all about the Data](https://www.conf42.com/Cloud_Native_2022_Michael_Cade_all_about_the_data) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
