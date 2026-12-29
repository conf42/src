# Treat Inference Optimizations Like Deployments: Evidence, SLO Guardrails, and Rollback

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Amulya Boyapati](https://www.conf42.com/speaker_Amulya_Boyapati) (Software Engineer @ Stealth), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Amulya_Boyapati_inference_deployments_rollback

## Abstract

AI platform teams now use batching, caching, model routing, quotas, and autoscaling as everyday production levers for inference cost and throughput. Yet these optimizations are often rolled out as assumed best practices, without defined success criteria. A batching policy that raises throughput for one workload can quietly break latency SLOs for another. A cache can degrade output quality, and a routing rule can add operational complexity that no one owns. DevOps teams would never ship code this way, and inference optimizations deserve the same discipline.

This talk introduces the Inference Optimization Decision Record, a lightweight artifact that brings change-management rigor to AI platform operations. Much like a deployment plan with canary gates, the record requires teams to document the observed problem, workload scope, baseline, and expected benefit. It also captures protected constraints such as latency, quality, and cost SLOs, along with evaluation metrics, the adoption threshold, rejection criteria, rollback conditions, the accountable owner, and a reassessment date. The record fits naturally into architecture reviews, production change approvals, and post-incident analysis.

The session applies the record to batching, caching, model routing, quota enforcement, and capacity and autoscaling decisions. It then maps public examples onto the record retrospectively, including Uber’s GenAI Gateway, CachedAttention’s KV-cache reuse, and Llumnix’s dynamic scheduling. This shows what evidence was publicly reported and where gaps remain. These organizations did not use the framework; the analysis demonstrates how it surfaces missing information.

Drawing on experience building inference and AI platform infrastructure at Google and Apple, Amulya will show how to turn optimization proposals into measurable, reversible operational decisions. Attendees will leave with a reusable template and a clear way to decide when an optimization ships, when it is rejected, and when it rolls back.

## How to cite this talk

Amulya Boyapati, "Treat Inference Optimizations Like Deployments: Evidence, SLO Guardrails, and Rollback", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Amulya_Boyapati_inference_deployments_rollback
