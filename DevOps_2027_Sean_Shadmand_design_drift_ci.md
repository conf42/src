# Design drift checks in CI for agent-built UI

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Sean Shadmand](https://www.conf42.com/speaker_Sean_Shadmand) (Founder @ Grum), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Sean_Shadmand_design_drift_ci

## Abstract

Coding agents build a feature fast, then the UI quietly drifts from the design system. A token changes, a component goes off spec, and review turns into please re-review prompts.

This talk shows how to catch that drift in CI, with plain deterministic checks. Write the design rules down once, turn them into checks that run on every agent-written change, and give the agent specific fix instructions when a check fails, much like a unit test.

I will show one real change going through that loop, where it works, where it breaks, and what still needs a human checking the work.

## How to cite this talk

Sean Shadmand, "Design drift checks in CI for agent-built UI", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Sean_Shadmand_design_drift_ci
