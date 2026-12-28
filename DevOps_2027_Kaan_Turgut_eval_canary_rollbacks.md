# DevOps for AI Agents: Eval Gates, Canary Releases and Rollbacks When the Model Changes Under You

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Kaan Turgut](https://www.conf42.com/speaker_Kaan_Turgut) (Forward Deployed Engineer @ Lenovo), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Kaan_Turgut_eval_canary_rollbacks

## Abstract

Traditional CI/CD assumes that if the code didn't change, the behavior didn't change. AI agents break that rule. A prompt tweak, a new tool, fresh retrieval data or a silent model update can change what your agent does, with no code change at all.

This talk applies proven DevOps practice to that problem. We'll treat prompts, tool definitions, model versions and evaluation datasets as versioned release artifacts, then build a pipeline that:

- runs offline evaluations on every pull request and blocks merges that drop quality
- releases agent changes to a slice of traffic first and compares scores live
- traces every model and tool call with OpenTelemetry's GenAI semantic conventions
- rolls back automatically when quality or cost crosses its limits

The demo uses GitHub Actions to catch a "harmless" prompt change that quietly breaks an agent, stop it before production, and show what the same change does when it ships unchecked.

You'll leave with a pipeline template and a checklist for releasing agents with the same discipline you already use for code.

## How to cite this talk

Kaan Turgut, "DevOps for AI Agents: Eval Gates, Canary Releases and Rollbacks When the Model Changes Under You", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Kaan_Turgut_eval_canary_rollbacks
