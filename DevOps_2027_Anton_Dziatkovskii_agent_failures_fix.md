# An Agent Marked Its Own Fix Done: Three Failures From a Six-Vendor Coding Fleet

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Anton Dziatkovskii](https://www.conf42.com/speaker_Anton_Dziatkovskii) (COO/CTO, Python and C++ engineer @ Palo Alto AI Research Lab), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Anton_Dziatkovskii_agent_failures_fix

## Abstract

I run Claude Code, Codex, Grok, Gemini, GLM and Mistral on five machines with one shared skill shelf, one rulebook and one incident journal. This talk is three failures from that setup, with the logs on screen.

One: an agent marked its fix done, and the test it wrote also passed on the broken code. Two: two agents agreed on a root cause, but they had used the same method, so the agreement proved nothing. Three: a health check reported a channel as active for five days while nothing came out of it.

What we still run after those three: the agent that wrote a change cannot mark it done; another vendor re-runs the evidence instead of reading the summary; a test counts only after it fails on the broken code; and the health check looks at the newest output, not at the process. Since August 2026 this lane produced 53 merged pull requests in 36 other people's repositories.

I will share the rule file we actually run.

## How to cite this talk

Anton Dziatkovskii, "An Agent Marked Its Own Fix Done: Three Failures From a Six-Vendor Coding Fleet", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Anton_Dziatkovskii_agent_failures_fix
