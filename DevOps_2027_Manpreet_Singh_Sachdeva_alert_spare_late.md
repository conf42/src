# The alert fired in time. Why was the spare still late?

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Manpreet Singh Sachdeva](https://www.conf42.com/speaker_Manpreet_Singh_Sachdeva) (Staff Software Engineer @ Walmart), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Manpreet_Singh_Sachdeva_alert_spare_late

## Abstract

A burst of 45 HTTP requests produced 24 missed deadlines with no intervention, 12 when scaling reacted to released work and zero when the controller could see the upstream queue. Would you enable that last rule?

We’ll replay the recorded timeline from this synthetic workload. The warning came 2.598 seconds before the scheduled arrival of the first request that missed its deadline in the untreated run. Preparing the spare worker took 2.344 seconds, well over the 750 ms readiness budget. The controller sent the first request to that worker just 197 ms before the reference arrival. The target was 500 ms.

Using the Deadline Warning Audit worksheet, we’ll score warning time, readiness and first use separately. Then we’ll account for unused starts and verify shutdown. You’ll leave with a repeatable way to decide when to automate a scaling rule and when to change the runbook, even after a test with zero missed deadlines.

## How to cite this talk

Manpreet Singh Sachdeva, "The alert fired in time. Why was the spare still late?", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Manpreet_Singh_Sachdeva_alert_spare_late
