# Developer observability, or how to stop redeploying just to add a log line

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/developer-observability-escapes-cicd-cycle-of-death

In short: Shai Almog (debugagent.com) at Conf42 Observability 2023 on developer observability, a fourth pillar for injecting logs and metrics into production.

Every developer knows the loop: a bug shows up only in production, the logs don't say enough, so you add a log line, open a PR, wait for review, wait for CI, deploy, wait for the bug to happen again, and find out you logged the wrong thing. Shai Almog, founder of debugagent.com and author of Practical Debugging at Scale, argued at Conf42 Observability 2023 that developers need a fourth pillar of observability next to logs, metrics and traces: one that lets them add a log or metric to running production code without a redeploy.

## What's wrong with the three pillars?

Nothing, for Ops. Almog calls logs, traces and metrics fantastic and essential. His complaint is that they are static. You can't add a log to a production system without a code change, and the same goes for metrics and custom spans.

He draws the path a single log line takes: development, pull request, review (sometimes two), merge, CI/CD and QA, production, then waiting for an end user to reproduce a flaky bug, only to discover the log missed the key value. Back to square one. "That's the CICD cycle of death," Shai Almog said at Conf42 Observability 2023, and he notes it gets nods from every crowd he shows it to.

## Why logging everything makes it worse

The obvious workaround is to log more, just in case. Almog's numbers for why that hurts: "Logging ingestion alone can account to a third of the total cloud costs." He also quotes a Reddit poster from r/devops: "A team just set a log level too high and burned through $100,000 in days." Overlogging slows the application, needs more resources, and still doesn't capture what you need, because privacy and security rules stop you from logging the truly valuable data. You end up with a bigger haystack and the needle still missing.

## The tools speak Ops, not code

His second complaint is the audience. Developers write logs, but Ops ingests them and SREs handle the incidents, so developers are guessing what someone else will find useful. The tooling talks about agents and entry points, not source lines. With microservices and serverless, many developers can only check their code through tests. And the hardest production bugs aren't crashes: they are cache misses or a stale cache that makes an item vanish from a listing, only in production. Ops can flush the cache, which he calls a blunt instrument.

## What developer observability looks like

The principle is to meet developers where they work, in the IDE or a browser, in terms of lines of code. You inject a log, metric or snapshot at a line in production, without changing the code. That cuts two stages out of the cycle: you can sit on a call with the customer while they reproduce the bug and add another log on the spot if the first wasn't enough.

He admits injecting is a scary word (a former employer banned it) and spends real time on security:

- **A management server in the middle.** Developers talk to the observability backend, never to production servers, unlike remote debugging.
- **A sandbox** that throttles an action using too much CPU and blocks expressions that try to change application state.
- **An administrative log** of every operation, so misuse leaves evidence.
- **PII reduction** that recognises patterns like credit card numbers and keeps them out of logs.
- **Block lists**, the most important one: stop anyone from adding logs to sensitive files, classes or packages, so a disgruntled developer can't print every password on the login path.

## The Lightrun demo

He demos Lightrun, noting he used to work there but no longer does. In IntelliJ IDEA, against a remote prime-counting app that prints no logs, he right-clicks a line and adds a log of a variable. It lands in the application log in order with the existing logs, ready for Elastic or piped back to the IDE. Tags let one action target a group of servers, say 500 tagged production out of 1,000. When his log burns too much CPU, the sandbox pauses it and restores it later on its own.

His favourite use isn't debugging at all: put a metric on a block of code to find out if it's ever reached before you change or delete it.

## Who should watch

Backend developers who debug production through other people's dashboards, and SREs who keep getting asked to raise log levels. It's a well-argued case for a tool category, with one vendor demoed, so treat the demo as an example rather than a recommendation.

## Related Conf42 talks

- Shai Almog on [debugging containers with kubectl debug and KoolKits](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits).
- Elinor Sapir on [debugging differently](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently).
- DeveloperSteve Coochin on [debugging Schrodinger's app](https://www.conf42.com/DevSecOps_2022_DeveloperSteve_Coochin_debugging_schrodingers_app).

[Watch Shai Almog's talk](https://www.conf42.com/Observability_2023_Shai_Almog_developer_forth_pillar)

[Watch the talk on YouTube](https://youtu.be/GMMlSgerzwA).

## Watch the talk

[Developer Observability - the Forth Pillar](https://www.conf42.com/Observability_2023_Shai_Almog_developer_forth_pillar) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
