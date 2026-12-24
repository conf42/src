# A Python sandbox for business rules, and the import that ate the disk

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/python-sandbox-rules-without-docker

In short: Zhiya Zang (TikTok) at Conf42 Python 2024 on a custom Python sandbox for rule execution, using resource limits, AST blocklists and interpreter pools

A rule engine runs thousands of tiny pieces of user-written Python, each a few milliseconds long. Wrap every one in a Docker container and the startup time is the workload. At Conf42 Python 2024, Zhiya Zang, Senior Software Engineer at TikTok, described the custom sandbox the team built instead: Linux resource limits for isolation, AST analysis for security, and an interpreter pool after they found that `import requests` alone could saturate a disk.

It is a short, focused talk that packs one design into three pillars: isolation, security and performance.

## Why not just use a VM or Docker?

The rules express business logic, written in Python because it is powerful and easy to read. Without isolation, rules for different purposes can interfere with each other or do things nobody intended, which threatens the engine's stability and security.

Virtual machines give strong isolation at a high cost in performance and resources. Docker is lighter, sharing the host kernel, and attractive for many workloads. But this engine executes numerous small tasks at high frequency, so container startup adds unacceptable latency, and even Docker's smaller overhead adds up at that scale. Hence a sandbox built for the job.

## Isolation: ulimit from the standard library

The first pillar uses Python's built-in `resource` module, a wrapper over the Linux `setrlimit` API, to cap CPU time, memory, stack size and file-system quota for the process. Two details make it more than a config file:

- Limits are set per rule execution and can change at runtime, so each rule gets the budget its business scenario needs rather than one global setting.
- A time guard watches the run time of each execution, so an infinite loop in someone's rule gets killed instead of holding a worker forever.

## Security: read the code before you run it

Resource limits are reactive; they fire while the code runs. The proactive layer parses each rule with Python's `ast` module, walks the tree to find every imported module and called function, and checks them against a blocklist at both module and function level. Malicious code is rejected without ever executing, which saves resources and avoids damage that no execution control could undo.

The other half is error handling. Rules run isolated from the core service, so an exception in a rule cannot crash it. Instead of failing silently, the sandbox captures the traceback and returns it to the rule's author so they can see which line broke.

## Performance: the import that ate the disk

The first design spawned a fresh sandbox process per request. Perfect isolation, terrible throughput: each new interpreter re-imports its packages from disk. As Zhiya Zang said at Conf42 Python 2024: "We found that with only 20 to 30 requests per second, the sandbox will exhaust the disk bandwidth and the time consumption for each request will increase from few milliseconds to hundreds of milliseconds or even several seconds."

The reproduction is small enough to remember: a rule that only does `import requests`, 16 processes on an 8-core machine with an SSD, and execution time climbs to 300 milliseconds for a rule that normally needs a few.

The fix has two parts. A pool of Python interpreters that get reused across executions, and preloading of the common libraries when each interpreter starts, so later rules find them already in memory. Library import time drops to almost zero and the disk I/O pressure goes away.

## Who should watch

Engineers building rule engines, plugin systems or any feature that runs user-supplied Python, and anyone weighing containers against process-level isolation for short-lived tasks. It is a design overview rather than a code walkthrough, and it does not go into how complete a blocklist can be in a language as dynamic as Python, so treat it as the skeleton to build your own threat model on.

## Related Conf42 talks

- Sohan Maheshwar on [serverless WebAssembly apps with Spin](https://www.conf42.com/Python_2024_Sohan_Maheshwar_serverless_webassembly_app_spin) at Conf42 Python 2024.
- Piotr Zaniewski on [sandboxes for multi-tenant GPUs](https://www.conf42.com/Kube_Native_2025_Piotr_Zaniewski_sandboxes_gpu_multitenant) at Conf42 Kube Native 2025.
- Ankur Gupta on [rules engines for governance](https://www.conf42.com/MLOps_2026_Ankur_Gupta_rules_engine_governance) at Conf42 MLOps 2026.

[Watch Zhiya Zang's talk](https://www.conf42.com/Python_2024_Zhiya_Zang_sandbox_dynamic_rule_execution)

[Watch the talk on YouTube](https://youtu.be/2uAVQxYeSgo).

## Watch the talk

[A Python Sandbox for Dynamic Rule Execution](https://www.conf42.com/Python_2024_Zhiya_Zang_sandbox_dynamic_rule_execution) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
