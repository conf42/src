# How Meta speeds up ML prototyping with Bento notebooks and Conda

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/meta-speeds-ml-prototyping-with-bento-and-conda

In short: Parul Gupta of Meta at Conf42 Python 2025 on Bento, Meta's internal Jupyter, plus Conda environments as notebook kernels to shorten research-to-prod.

The slow part of shipping a model is often the loop before production: massaging data, trying a hypothesis, losing the kernel when the laptop sleeps, starting again. At Conf42 Python 2025, [Parul Gupta](https://www.conf42.com/Python_2025_Parul_Gupta_ai_ml_prototyping), a production engineer on Meta's Python Language Foundation team, described how Meta attacks that loop with Bento, its internal Jupyter distribution, and with Conda environments that escape the monorepo's one-version rule.

It is a short talk and a tour of ideas rather than a how-to. Nothing here is downloadable; the value is seeing which annoyances a company of Meta's size decided were worth engineering away.

## The AI lifecycle is a loop with lots of back-arrows

Gupta opens with a confession: when she started, she thought the AI lifecycle was linear. Collect data, train, test, deploy, done. It turned out to be a cycle full of revisions: product scoping, data engineering, model development, deployment, monitoring, business analysis, with arrows going backwards between most of them. She calls the data engineering and model development stages ML prototyping, and argues that making them faster speeds up the whole delivery of AI.

The standard tools for that stage are Jupyter notebooks (language-agnostic, backend-agnostic, good for feature work and hacky experiments) and Conda (isolated environments with pinned packages). Meta's work is about bending both to its scale.

## Bento: notebooks that survive Wi-Fi

Bento is Meta's internal Jupyter, tuned to the internal codebase and able to run code on different servers inside the company. The improvements she lists:

- **Scheduled notebooks.** Inspired by Papermill, Bento can rerun a notebook at any cadence on any server, privacy-aware, for recurring reports and model checks.
- **Persistent sessions.** Lose the network or close the laptop and a long-running execution keeps going; reopen the session later, possibly from another server, and the computed data is still there. Anyone who has watched a four-hour cell die with the Wi-Fi will understand why this one exists.
- **Cross-platform debugging.** One click on a Python file in VS Code at Meta drops you into a debugging session or a notebook with the dependencies you need, and notebooks also run inside VS Code, so moving in and out of the IDE is cheap.

She also mentions data privacy and security review integrations, serverless support, better SQL cells, multi-language kernels and autosuggestions from internally developed GenAI agents, without going into each.

## Conda versus the monorepo

The second half is about versions. Meta is a large monorepo with one version of each dependency across all projects. That is great for consistency and painful for a researcher who wants to try a different library version before committing to it. Conda sits at the other end: full control of dependencies, packaged as a portable, self-contained environment the user can reach from anywhere. Meta's Conda setup also adds telemetry on errors, package usage and vulnerability checks, so freedom doesn't mean flying blind. Gupta presents it as a newer addition meant to bring the open source experience inside in a controlled way, so researchers onboard faster and can work with their GitHub projects more freely.

## The combination is the point

Her last idea is the one to take home: run a Conda environment as the Jupyter kernel behind a notebook. Researchers get the notebook's interactivity and the environment's version freedom at once, which she says brought research and production development much closer together and reduced cost. She does not give numbers, so take it as a design pattern rather than a benchmark.

## Who should watch

Platform and developer-experience engineers who support data scientists, especially in monorepo shops wrestling with the same version tension. Individual data scientists will mostly get ideas to ask their platform team for.

## Related Conf42 talks

- [MLOps: From Jupyter to Production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) by Tomas Fernandez of Semaphore at Conf42 Machine Learning 2024, the next step after the notebook.
- [Affordable ML Platform](https://www.conf42.com/Machine_Learning_2024_Zhiya_Zang_affordable_platform) by Zhiya Zang of TikTok at Conf42 Machine Learning 2024, another big-company view of ML tooling.

[Watch Parul Gupta's talk](https://www.conf42.com/Python_2025_Parul_Gupta_ai_ml_prototyping) or the [YouTube recording](https://youtu.be/GqIgy_wVNfA).

## Watch the talk

[Accelerating AI Lifecycle: Meta's Fast ML Prototyping Insights](https://www.conf42.com/Python_2025_Parul_Gupta_ai_ml_prototyping) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
