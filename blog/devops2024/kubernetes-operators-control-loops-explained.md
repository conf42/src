# A Kubernetes operator is a control loop that knows your database

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/kubernetes-operators-control-loops-explained

In short: Rohit Mishra (Google Cloud) at Conf42 DevOps 2024 on control loops, CRDs and building a Redis operator with Operator SDK

You apply one Deployment and go fetch coffee; behind your back, four separate control loops hand the work along until three Nginx containers exist. At Conf42 DevOps 2024, [Rohit Mishra](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators), Senior Customer Engineer at Google Cloud, used that chain to explain what Kubernetes operators really are: custom control loops plus the operational knowledge a human used to carry around, packaged so the cluster can run stateful workloads for you.

The talk builds bottom-up, from control plane architecture to a working Redis operator scaffolded with Operator SDK and run against a local kind cluster. It is a solid first look under the hood if you have used CRDs without ever writing the controller behind one.

## What does a control loop actually do?

Mishra starts with the controller manager, the control plane component that runs Kubernetes' built-in control loops. Each loop watches one kind of API object, compares the desired state you declared with what it observes in the cluster, and acts or asks another controller to act. That is what keeps three replicas at three after one crashes overnight.

He traces a Deployment end to end. The API server persists it; the deployment controller asks for a ReplicaSet; the ReplicaSet controller sees zero of three pods and asks for three; the scheduler finds nodes; each node's kubelet, itself a loop, notices pods assigned to it and starts the containers. The user asked for one object. He also shows the real ReplicaSet controller code on GitHub, which boils down to computing the difference between desired and observed pods and creating or deleting accordingly.

Every controller, whatever framework built it, has three parts in his model: an informer that watches state and handles resync, a work queue that buffers changes and retries failures, and the events themselves (add, update, delete). He recommends the O'Reilly book *Programming Kubernetes* and Andrew Chen and Dominik Tornow's writing on Kubernetes mechanics for the gory details.

## Why doesn't Kubernetes lock anything?

The section most worth rewinding for is optimistic concurrency. Locking shared state would hurt performance and scale, so Kubernetes does not do it. Every resource carries a resource version; if you fetch an object, modify it and write it back after someone else changed it, the API server rejects your write because you were working on stale data. The client, usually a controller, is expected to requeue, refetch and try again. If you have ever seen a conflict error from a controller and wondered whether something was broken, this is why it is normal.

## So what makes a controller an operator?

"Operators are basically control loops, or you can think of them as custom control loops and more," Rohit Mishra said at Conf42 DevOps 2024. The more is operational intelligence. CoreOS introduced operators in 2016 to codify what the people running a workload in production know. His running example is a database: backups, snapshots, point-in-time recovery, transaction log archiving, replicas and high availability. Fine by hand for two or three databases, impossible for thousands.

An operator has two building blocks. Custom resources, available since Kubernetes 1.7, extend the API with your own kinds, defined and validated by a CustomResourceDefinition. Istio, Linkerd, Flux and Argo all lean on them. But a custom resource on its own does nothing: it gets persisted, you can query it, and no loop in the cluster knows what to do with it. The custom controller is the missing piece, and the two together are the operator.

## Which framework should you use?

He walks the tooling: Kubebuilder, maintained by SIG API Machinery, provides the manager, client, cache, reconciler and webhook packages; Operator SDK, from CoreOS and Red Hat, builds on it with scaffolding, code generation and automated tests, and lets you write operators in Go, Ansible or Helm. If Python is your language, he points at Kopf. Go helps if you want to read Kubernetes internals, but it is not a requirement.

## The Redis operator demo

The commands are short: `operator-sdk init --domain acme.io`, `operator-sdk create api --group cache --version v1alpha1 --kind Redis`, then `make generate`, `make manifests` and `make install run` to run the controller locally against the kind cluster. The reconciler looks up the Redis resource, handles finalizers on delete, then finds or creates a Deployment and corrects any drift between the requested size and the observed replica count.

Applying a Redis resource with three replicas produces a Deployment with three healthy pods. Deleting the Redis resource deletes the Deployment too, because the controller sets an owner reference on it; without that, he notes, the built-in controllers would own the Deployment instead of yours. He also suggests where to take it: enforce non-root containers, read-only file systems or approved image tags in the controller, so users get a simple abstraction with your rules baked in.

## Who should watch

Platform engineers about to write their first operator, and anyone who installs operators daily and wants to know what they are doing in the cluster. Kubernetes basics are assumed; Go is not.

## Related Conf42 talks

- Natalie Pistunovich on [a Kubernetes operator for a distributed database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database) at Conf42 Cloud Native 2021.
- Stephen Atwell on [continuous delivery for stateful applications](https://www.conf42.com/Database_DevOps_2026_Stephen_Atwell_cd_stateful_applications) at Conf42 Database DevOps 2026.
- Samuel Baruffi on [bootstrapping clusters with EKS Blueprints](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints) at Conf42 DevOps 2024.

[Watch the talk on YouTube](https://youtu.be/_WDaKgFrj8A).

## Watch the talk

[Deep Dive into Kubernetes Operators: Learning the "Why", "How" & "What" of DevOps's Best Friend](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
