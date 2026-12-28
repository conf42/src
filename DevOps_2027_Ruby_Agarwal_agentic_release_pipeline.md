# Agentic Release Engineering: Beyond the Green Pipeline

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Ruby Agarwal](https://www.conf42.com/speaker_Ruby_Agarwal) (Vice President of Engineering @ Avaya LLC), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Ruby_Agarwal_agentic_release_pipeline

## Abstract

A green pipeline tells you that the build passed. It does not tell you that production is ready.

Modern delivery systems are very good at validating code: builds complete, tests pass, security scans are clean, and artifacts are promoted. Yet releases still fail because the risks that matter often sit outside the pipeline—configuration drift, dependency health, capacity, environment differences, incomplete rollback paths, or operational signals that are never part of the release decision.

This session looks at how an agentic approach can close that gap.

Instead of treating release readiness as a fixed checklist, agents can gather context across the delivery and runtime environment: recent changes, service health, dependency state, capacity signals, known incidents, rollback readiness, and deployment history. That context can be used to surface risk, challenge assumptions, and recommend whether a release should proceed, pause, or require additional validation.

The agent does not replace the pipeline or become the final authority. It adds situational awareness that traditional CI/CD systems were never designed to provide.

The goal is to evolve from “did the pipeline pass?” to “is this change safe for this environment, right now?”

Because deployment automation gets software into production.

Agentic release engineering helps decide whether production is ready to receive it.

## How to cite this talk

Ruby Agarwal, "Agentic Release Engineering: Beyond the Green Pipeline", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Ruby_Agarwal_agentic_release_pipeline
