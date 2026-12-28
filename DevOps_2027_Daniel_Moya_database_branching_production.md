# Git-Like Database Branching in CI/CD Without Slowing Down Production

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Daniel Moya](https://www.conf42.com/speaker_Daniel_Moya) (Founder & Database Architect @ HeliosDB / Dimensigon), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Daniel_Moya_database_branching_production

## Abstract

Code has had instant branching for decades, yet databases remain the slowest bottleneck in DevOps pipelines. Teams either share fragile staging databases, wait on slow dump-and-restore jobs, or run tests against empty mocks that miss real schema and data edge cases.

This session walks through practical database branching architectures for DevOps and CI/CD using **HeliosDB Nano** (Apache-2.0, PostgreSQL-compatible). We break down the real engineering trade-offs between five branching modes—**SOFT**, **EPHEMERAL**, **ADAPTIVE**, **EAGER**, and **HARD**—and show how to match each mode to concrete pipeline workloads:

- **Disposable CI checks & agent sandboxes (`EPHEMERAL` / `SOFT`):** Zero-hook MVCC forks with automatic TTL expiration and 0% write overhead on `main` even with 100+ live branches.
- **Long-lived staging & analytics (`ADAPTIVE`):** Keeps `main` writes untouched while background-hydrating hot tables for native-speed scans.
- **Read-heavy & non-time-travel environments (`EAGER` / `HARD`):** Instant native-speed branch reads via copy-on-parent-write or detached snapshots for release checkpoints and migration rehearsals.

Attendees will see live CLI/SQL examples (`CREATE DATABASE BRANCH`, `USE BRANCH`, TTL expiry, and migration dry-runs) and leave with a clear decision framework for bringing safe, isolated database branches into everyday CI/CD workflows.

## How to cite this talk

Daniel Moya, "Git-Like Database Branching in CI/CD Without Slowing Down Production", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Daniel_Moya_database_branching_production
