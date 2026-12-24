# Your APM says what broke, not which line, so ask the server

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/apm-says-what-broke-not-why

In short: Shai Almog (Lightrun) at Conf42 Python 2022 on continuous observability, adding logs, snapshots and metrics to running production code

An APM dashboard can tell you a web service got slow. It cannot tell you which line of code did it. At Conf42 Python 2022, Shai Almog, Developer Advocate at Lightrun, made the case for continuous observability: instead of instrumenting everything up front, you ask the running server a specific question, a log line, a snapshot, a counter, and it instruments just that spot, with no redeploy.

Honest scope: this is a vendor talk, and the demos are Lightrun's product, but the argument about where APMs and logs run out applies whatever tool you use.

## Why are logs and APMs not enough?

Almog loves APMs and says so. "When I started, we used to monitor the server by kicking it and listening to see if the hard drive was spinning properly," Shai Almog said at Conf42 Python 2022. Kubernetes-scale deployments made dashboards essential. But the dashboard is a check engine light: it points at a performance problem or an error spike, then you drop from a jet engine to stone tools, grepping logs and hoping the line you need is there.

Usually it is not, because you cannot log everything: billing and performance would suffer, and nobody knows in advance where the bugs will be. So the loop is add a log, go through CI/CD and QA, reproduce in production with fingers crossed, repeat. That can take hours per round while the bug stays live.

APMs have their own physics problem. The more you instrument, the more runtime overhead, the more hosts, the more complexity. "By observing, we effectively change some of the outcome," he said, a line he thinks Schrodinger should have delivered. Vendors let you tune the ratio of observability to performance, which means less data exactly when you need more.

Traditional debuggers are no answer either: insecure remotely, they can block a server, and they stop at one machine and one language.

## How continuous observability works

The developer works in the IDE (he demos PyCharm and VS Code) through a plugin. Requests go to a management server, SaaS or on premises, which talks to a small agent on the production or staging servers. Developers never touch production directly; ops keep the line between dev and ops, they just connect the agent. Because the tool is surgical, it costs almost nothing when idle and only pays overhead at the one spot you asked about.

## What he showed

- **Dynamic logs** in a Flask hello world: inject a log of any expression at runtime, piped to the IDE or merged with the app's own logs.
- **Snapshots:** like a breakpoint that does not break. It captures the stack and variables without stopping the thread, so no user waits on your debugging. Conditions can narrow it to one user.
- **Apache Airflow:** workers are short-lived, so by the time you set a snapshot the worker is gone. Tags apply actions to every agent that comes up with that tag.
- **Polyglot:** the same log flow on a Kotlin prime counter, and metrics on a Java demo: counters, method duration and tic-toc timing of a code block, which can be piped to StatsD and Prometheus.

## The safety bits

Expressions run in a sandbox; anything too expensive or that changes state is rejected. The agent pulls requests from the server rather than the other way round, so the server can sit behind a firewall. PII redaction masks patterns such as credit card numbers before they reach logs, and a blocklist stops developers from placing actions in sensitive files, classes or methods. Supported runtimes at the time: JVM languages, Node.js and Python.

## Who should watch

Python and backend developers who live in the add-a-log-and-redeploy loop, and SREs deciding how much production access developers should have. If you want a vendor-neutral survey, look elsewhere; if you want to see the idea working end to end, this is a tidy demo.

## Related Conf42 talks

- Shai Almog on [debugging Node.js with Lightrun](https://www.conf42.com/JavaScript_2021_Shai_Almog_Debug_NodeJS_Lightrun) at Conf42 JavaScript 2021.
- Shai Almog on [debugging containers with kubectl debug and KoolKits](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits) at Conf42 Cloud Native 2022.
- Elinor Sapir on [debugging differently](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently) at Conf42 Cloud Native 2023.

[Watch Shai Almog's talk](https://www.conf42.com/Python_2022_Shai_Almog_polyglot_cloudnative_debugger_beyond_apm)

[Watch the talk on YouTube](https://youtu.be/rNAyylLyBdc).

## Watch the talk

[The Polyglot Cloud Native Debugger - Going Beyond APM](https://www.conf42.com/Python_2022_Shai_Almog_polyglot_cloudnative_debugger_beyond_apm) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
