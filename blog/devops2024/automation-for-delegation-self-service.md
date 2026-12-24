# The best automation is the one you can hand to the next team

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/automation-for-delegation-self-service

In short: Mandi Walls (PagerDuty) at Conf42 DevOps 2024 on reducing toil by turning siloed expertise into safe, auditable self-service automation

Mandi Walls, DevOps Advocate at PagerDuty, makes a sharp point at Conf42 DevOps 2024: the automation that pays off most is not the script you run for yourself but the one you design so another team can run it safely without you. Write automation for delegation, treat it as an internal product with users, and toil starts moving off the expert's plate instead of piling up in a ticket queue.

It is a vendor-light talk; PagerDuty and its Rundeck-based automation platform get a mention only in the last minute.

## Why is Alice stuck in a ticket queue for a sandbox?

Walls builds the talk around one painfully familiar example. Alice, a developer on a microservice, needs a sanity-check environment in the development cloud account before pushing to the main pipeline. Compliance rules mean she cannot create it herself, so she files a ticket. FinOps reviews it first and bounces it if her team is over budget or has too many old environments. If it passes, it joins the cloud ops queue and gets done eventually.

Nobody in the story is doing anything wrong. Each team has real expertise: developers know libraries and runtimes, FinOps knows spend and budgets, cloud ops knows access, security and how it all fits together. As organisations grow, that expertise silos naturally and is hard to cross-train. The result is that "a lot of the work that goes into getting software from idea to production has nothing to do with the application code itself," Mandi Walls said at Conf42 DevOps 2024.

## Is automation AI?

A short side quest, because people ask. AI can help you write automation, with more luck if your stack is open source and well documented online, and less if it is homegrown or hidden behind a support portal. But automation is not AI: it does not learn and grow with your systems, and you still invest people hours in maintaining it. No margarita while the scripts run themselves.

She is equally frank about the drawbacks: loss of expertise (keep newer engineers in the workflow so they can handle what the automation cannot), brittleness (automation must change when the services and dependencies change), and the bad-management mirror image of the margarita dream, the boss asking why anyone is still employed.

## What makes automation safe to delegate?

Borrowing from Lee Atchison's book Architecting for Scale, she lists the properties automation should share with good software: testable, flexible rather than hard-coded, reviewable, in version control, applicable to related systems rather than a one-off, and repeatable and auditable. Her rant on the shared-systems point is worth the price of admission: two teams on either side of a cubicle wall running the same platform but compiled separately, so binary incompatible that they cannot share a single script.

Delegation adds user-facing requirements, which is where she draws the line to platform engineering:

- **Support how users work**: some want a CLI, some a web button, some a Backstage module.
- **Helpful results**: not just an error, but that you are over budget or already have six environments and should clean one up.
- **Consistency**: the same naming, options and error style everywhere; no jargon or inside jokes.
- **Documentation in context**, so people do not come back to you on Slack.

In the finished version of the Alice story, she logs into the automation platform, sees the jobs for her team, clicks provision, the budget check runs without a human, and every run is logged. When her colleague Ben finds the account full on Friday, he can see Alice's environment from Thursday and ask whether she is done with it.

## What should you automate first?

Two lenses. The first plots tasks on simple-to-sophisticated against no-impact-to-high-impact; for incident response that runs from read-only info gathering and performance checks, through restarts and diagnostics, up to multi-service rolling restarts, rollback and redeploy, and failover. The second is the classic XKCD frequency-times-duration chart: if cloud ops provisions environments 40 times a week, the hours add up fast. Even quarterly jobs are worth automating, she adds, precisely because nobody remembers how to do them.

Then there is the maturity path: automation opportunities in the backlog, human-initiated automation (where most of it lives), automation with oversight on a trigger, automation with a fallback to a human when it fails, and finally tasks that are just monitored as metrics instead of tickets.

## Who should watch

SREs and ops engineers drowning in request tickets, and anyone starting a platform team who wants a framework for deciding what to turn into self-service. It pairs well with Dylan Etkin's developer-side take on toil from the same event.

## Related Conf42 talks

- Dylan Etkin on [treating toil automations as experiments](https://www.conf42.com/DevOps_2024_Dylan_Etkin_dont_toil_automate), from the same event.
- Mandi Walls's earlier talk on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil) at Conf42 SRE 2021.
- Anurag Gupta on [fixing runbooks with generative AI](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks).

[Watch Mandi Walls's talk](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil)

[Watch the talk on YouTube](https://youtu.be/jbFxZZkhEvQ).

## Watch the talk

[Reduce Toil by Improving Your Automation](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
