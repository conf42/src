# Stop Bad Releases Before Promotion: A Kubernetes Health Gate for Your CI Pipeline

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Narayana Vemburaj](https://www.conf42.com/speaker_Narayana_Vemburaj) (Site Reliability Engineering Leader @ Equifax Inc), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Narayana_Vemburaj_kubernetes_health_gate

## Abstract

Most pipelines treat "kubectl apply succeeded" as success. The Deployment can still be stuck: replicas crash-looping, an image tag that doesn't exist, Pods that can't be scheduled, or a rollout that silently missed its progress deadline. By the time someone notices, the release has already been promoted to the next environment.

This talk shows how to add a small, honest health gate between "deploy" and "promote". We'll look at which Kubernetes controller signals actually mean a rollout is broken, how to collect them as machine-readable evidence, and how to fail the pipeline with a clear reason instead of a vague timeout. Then we'll make rollback part of the pipeline too: preview it with a server-side dry run, apply it only when a human or policy says so, and wait until the Deployment is healthy again.

Everything is demonstrated live on a local kind cluster with GitHub Actions, using a free open-source CLI (`pip install riskroll`) and the equivalent plain kubectl commands, so you can copy the pattern into any CI system.

**Takeaways:**

1. The Deployment and Pod signals worth gating on, and the ones that mislead.
2. A drop-in CI step that fails with evidence, not a timeout.
3. A preview-first rollback step with verification.

**Audience:** DevOps, platform and release engineers.

## How to cite this talk

Narayana Vemburaj, "Stop Bad Releases Before Promotion: A Kubernetes Health Gate for Your CI Pipeline", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Narayana_Vemburaj_kubernetes_health_gate
