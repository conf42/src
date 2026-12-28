# Four Incidents Nobody Saw Coming: Case Files from an AI SRE

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Costa Tsaousis](https://www.conf42.com/speaker_Costa_Tsaousis) (Founder and CEO @ Netdata), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Costa_Tsaousis_incidents_sre_ai

## Abstract

Postmortems are where engineers learn the most, so this talk is four of them, all from customer environments with identifying details removed.

A traffic spike filled the kernel audit queue, two configuration sources disagreed on what to do next, and servers panicked and rebooted. A scheduled cleanup job disconnected thousands of clients, and the reconnect storm filled message queues for two hours, with no alert or error. An engineer's AI assistants ran maintenance across dozens of systems in parallel and backed up disk I/O. A denial-of-service attack in a regulated environment showed up 20 minutes before the installed security software caught it.

For each case, we show the evidence that cracked it, the signal a human would have missed, and the order in which the failure spread. We close with what these cases taught us about which incidents alert rules can never catch.

**You will leave with:**

- Four real failure patterns to check in your own systems
- Why process-level and per-second data cracked cases logs could not
- Where alert-based monitoring leaves blind spots

## How to cite this talk

Costa Tsaousis, "Four Incidents Nobody Saw Coming: Case Files from an AI SRE", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Costa_Tsaousis_incidents_sre_ai
