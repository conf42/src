# Migrating High-Volume Digital Banking to AKS: Practical Lessons in IaC, GitOps, and FinOps

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Ewuji John](https://www.conf42.com/speaker_Ewuji_John) (Senior DevOps Engineer @ Wema Bank), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Ewuji_John_aks_banking_gitops

## Abstract

Migrating a digital-banking estate to Kubernetes is not a containerisation exercise. It is a platform change that affects reliability, release governance, security boundaries, observability, and cost accountability at the same time. The hardest part is not standing up an AKS cluster; it is making Dev, QA, UAT, and Production behave consistently enough that a release is predictable, diagnosable, and financially sustainable.

This talk shares a practical blueprint for moving enterprise .NET services toward Azure Kubernetes Service using infrastructure as code, disciplined delivery pipelines, and platform-level guardrails. It explores how Terraform and Bicep can establish repeatable Azure foundations; how Azure DevOps pipelines and GitOps-style promotion can make environment changes traceable; and how shared platform patterns reduce the operational drift that makes banking releases risky.

The session goes beyond tooling. It covers the trade-offs behind environment parity, identity and access boundaries, configuration and secret management, deployment strategy, and service ownership. It also explains how observability becomes useful only when application, platform, and customer-impact signals are connected: traces and infrastructure health need clear service objectives, actionable alert paths, and a dependable incident workflow. Dynatrace is used as an example of how teams can bring those signals together without treating dashboards as a substitute for operational discipline.

Finally, the talk treats cost as a first-class design constraint. Attendees will learn how right-sizing, autoscaling, non-production scheduling, tagging, budget ownership, and Terraform pull-request reviews can turn FinOps from an end-of-month reporting exercise into an engineering feedback loop. The result is not simply AKS adoption, but a platform that lets teams release banking services with greater control, visibility, and confidence.

## How to cite this talk

Ewuji John, "Migrating High-Volume Digital Banking to AKS: Practical Lessons in IaC, GitOps, and FinOps", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Ewuji_John_aks_banking_gitops
