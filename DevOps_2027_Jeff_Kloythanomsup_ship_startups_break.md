# Ship fast, break nothing: CI/CD for vibe-coded startups

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Jeff Kloythanomsup](https://www.conf42.com/speaker_Jeff_Kloythanomsup) (Founder & Lead Consultant @ Net Ninjas Consulting), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Jeff_Kloythanomsup_ship_startups_break

## Abstract

AI coding tools made writing code cheap. The hard part moved to checking that code and shipping it safely. In a lot of the startups I talk to, the pipeline now does the job of a senior engineer who reviews every change. Many of them never hired that engineer. I’m starting to see two failure modes: no pipeline at all, with deploys from a laptop, or a pipeline nobody trusts, where flaky tests teach everyone to merge anyway.

This talk walks through three pipelines, each sized to a stage. The first is a safety net for a team of one. It uses branch protection, required checks, secret scanning with push protection, automated dependency updates, static analysis, and deploys through OIDC instead of stored cloud keys. The second is a trunk-based delivery line for 2 to 10 engineers, with a check suite under 10 minutes, a Terraform plan on every pull request, ephemeral preview environments, and gradual rollouts with automatic rollback.

The third setup treats coding agents as untrusted contributors. Each agent gets its own identity and short-lived, least-privilege tokens. It can open pull requests, but it can’t merge, approve its own work, or edit workflow files. Each setup builds on the one before, and each comes with a list of what to leave out on purpose. Kubernetes and a platform team cost more than a five-person startup can carry.

The examples use GitHub Actions and AWS, and GitLab CI, Azure, and Google Cloud have direct equivalents. Every viewer gets three free takeaways with no email form: a 10-check scorecard with a starter workflow file, a one-page sheet for measuring the four DORA metrics, and an agent permissions policy. How much of the code in your production right now did a human actually read?

## How to cite this talk

Jeff Kloythanomsup, "Ship fast, break nothing: CI/CD for vibe-coded startups", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Jeff_Kloythanomsup_ship_startups_break
