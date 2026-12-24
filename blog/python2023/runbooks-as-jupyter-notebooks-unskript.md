# Your runbook should be a Jupyter notebook you can actually run

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/runbooks-as-jupyter-notebooks-unskript

In short: Doug Sillars (unSkript) at Conf42 Python 2023 on turning runbooks into Python Jupyter notebooks that automate CloudOps work, from pod logs to AWS quotas

A runbook is a checklist, and a Jupyter notebook is a checklist that executes. At Conf42 Python 2023, Doug Sillars, Head of Developer Relations at unSkript, makes the case for writing operational runbooks as Python notebooks, then demos unSkript, the company's open-source runbook automation tool built on Jupyter, from a Kubernetes log check to an AWS service quota report that refreshes itself daily.

It is a vendor talk showing the speaker's own product, and an open-source one, with a practical idea underneath that works whatever tool you use.

## Why runbooks, and why the usual way fails

Sillars opens with a figure: application support and operations take up to 55% of developer time. Good internal documentation cuts that down. He leans on a well-known blog post by an SRE at some of the world's busiest gambling sites, where downtime is directly lost money: with good runbooks, issues were resolved faster, escalations were simpler, onboarding and training got easier, and the docs stayed current because people used them.

The catch is the price. That engineer's boss gave him a seven-month kick-off to review every outage of the previous 18 months and write hundreds of runbooks, then 10% of his time to keep them up to date. Most teams get nothing like that, so the question is how to get there faster.

## What notebooks get right

His list of why Jupyter suits the job: notebooks live online, so the runbook isn't stuck on someone's laptop during an outage; they are plain Python, with no domain-specific language and no YAML; markdown cells document each step and its inputs; and because every step is code, every step can be automated.

The first example is a Kubernetes health check: list the pods, fetch each pod's logs, scan the last hour for warnings with a small Python script, and post them to Slack. As Doug Sillars said at Conf42 Python 2023, "nobody reads the logs", so a scheduled job that reads them for you is the point. Three of its four actions were prebuilt; he wrote the last one and opened a PR to the open-source repo.

## Building a runbook in minutes

The live demo runs the Docker install of unSkript. Credentials for clouds, databases, observability and CI/CD tools, Kubernetes and Slack are stored once, so actions never show a key; anything missing can go through a REST API or SSH. Input parameters such as the AWS region feed every action. He drags in a prebuilt action to filter EC2 instances in us-west-2, saves the result to a variable, prints it, and shows that the next step could restart those instances (he declines, since some are in production).

## Service quotas: the limit you find out about by failing

The best example came from a customer whose automations failed because they had quietly hit AWS service quotas. Elastic IPs for EC2, for instance, are limited to five per region, and each quota hides behind a service name and an opaque code such as L-CEED54BB. His runbook gets each VPC quota, checks usage, flags anything past 50%, and can request an increase: NAT gateways per availability zone sat at four of five, he asked for ten, and AWS answered with a 200 and queued the request.

Then he went further. Iterating over all 222 AWS service names collects roughly 2,600 quotas, which an action writes to a Google Sheet, run every day; in the week he had been running it, four or five new ones appeared daily. The output also feeds the unSkript docs, so the codes can be looked up without the API calls.

## Who should watch

SREs, DevOps and platform engineers whose runbooks live in a wiki nobody trusts, and Python developers who keep getting dragged into operations. Expect a product demo, but the pattern of runnable, documented, schedulable notebooks is the takeaway.

## Related Conf42 talks

- Doug Sillars on [pairing a chatbot with DevOps automations](https://www.conf42.com/Cloud_Native_2023_Doug_Sillars_pairing_chatbot_building_devops_automations) at Conf42 Cloud Native 2023.
- Anurag Gupta on [using generative AI to fix runbooks](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) at Conf42 Incident Management 2023.
- Mandi Walls on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil) at Conf42 SRE 2021.

[Watch Doug Sillars's talk](https://www.conf42.com/Python_2023_Doug_Sillars_automate_cloudops_operations)

[Watch the talk on YouTube](https://youtu.be/eilVdQQgo9Q).

## Watch the talk

[Automate your CloudOps and Spend Less Time Doing Operations](https://www.conf42.com/Python_2023_Doug_Sillars_automate_cloudops_operations) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
