# Good intentions don't scale chaos engineering. Mechanisms do

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/chaos-engineering-adoption-mechanisms-aws

In short: Adrian Hornsby (Amazon Web Services) at Conf42 Chaos Engineering 2020 on the mechanisms, first team and hypothesis habits that get chaos engineering adopted

The first thing to fix about chaos engineering is the name. At Conf42 Chaos Engineering 2020, [Adrian Hornsby](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks), Principal Technologist for architecture at Amazon Web Services, gave eight tips for teams stuck at the start, numbered from zero: don't call it chaos, build mechanisms instead of asking people to try harder, start with the middle team, measure MTTR, and make the hypothesis the main event.

It's an adoption talk, not a failure-injection talk. His own open-source failure-injection tools only get a brief mention at the end.

## Tip zero: don't call it chaos engineering

Hornsby asked on Twitter what was stopping wide adoption, and the top answer was that there's enough chaos in prod already. The follow-up showed why: teams spend their time fighting fires, so chaos engineering looks like extra work on top.

Every customer he's seen struggle had the same blocker: leadership hears "chaos" and stops listening. So call it engineering. He numbers this one zero because it's a requirement, not a tip.

## Why do good intentions fail?

His favourite internal Amazon story: Jeff Bezos shadowing a customer service rep who glances at a ticket and predicts, correctly, that the customer wants to return a table. They'd had thousands of those in two weeks. Telling everyone to care more and try harder changed nothing, because people were already trying their best.

What worked was an Andon cord, borrowed from Toyota's 1902 silk looms and later its car lines, where anyone who spots a defect can stop production and gets thanked for it. Amazon gave customer service reps the equivalent: pull a listing with a known defect. For one item wrongly listed as including a recharge cable, contacts per unit fell from 33% to 3.7%.

If chaos engineering is stalling, Hornsby argues, you're missing a mechanism, and a mechanism has three parts: a tool, adoption, and audit.

## Start from data about your own fires

Ask a team for its five most painful outages of the last two years and, in his experience, nine companies out of ten answer from gut feeling and recent memory. His usual suspects: it's always DNS, configuration drift, SSL certificate expiry, deployment failures and third-party links. None of those is about coding skill.

He's candid about operator error: he deleted a production database twice and wasn't fired, because the real causes were no guardrails, an identical terminal for test and prod, and being interrupted every few seconds during a fire. Amazon's postmortem process, Correction of Errors (COE), asks what happened, the customer impact and blast radius, the contributing factors, the data behind them, lessons learned, and corrective actions with a due date (two weeks by default). Never stop at operator error.

The audit is a weekly operational review with leadership where a weighted wheel of fortune picks which service team presents its metrics and COE follow-ups. Adoption comes through a policy engine that codifies best practices into checks, scores every team, and puts the scores in front of leadership. He calls it a tool to amplify social pressure.

## Pick a Trojan horse and one metric

You never go from zero to 100 across a company. Don't start with the best team, because they're already doing well and nothing visibly changes. Don't start with the worst, who still need infrastructure as code and to shut port 22. Start in the middle.

Measure one thing: mean time to recovery. Outages make smart people sweat, swear and get temporarily stupid; practice reduces the fear, and less fear means faster recovery. "For me, the essence of chaos engineering is training the team to be confident," Adrian Hornsby said at Conf42 Chaos Engineering 2020.

## Over-index on the hypothesis

His most practical tip costs nothing. Put everyone connected to the service in a room (engineers, project managers, designers, the CTO), state a hypothesis such as "what happens if my database goes down", and have each person write their prediction on paper without talking. Discussion produces convergence towards the loudest voice; writing produces divergence. In every meeting he's run, people disagreed, which exposes stale specifications and assumptions before any experiment runs.

## Break things early, locally, and with people

Chaos belongs early in the journey, like security. New hires on his old teams built a small API with a health check and made it as resilient as they could in Docker, using tools like `docker stop`, `wrk` to DDoS their own health endpoint, `stress-ng`, `tc` for latency and `iptables` to block DNS. Should a saturated box answer the API or the health check? Get it wrong and the load balancer pulls the instance.

Keep a blast-radius mindset, and assume anything unverified is broken: backups, auto scaling, multi-AZ (AZs do fail), self-healing, and people. In one experiment he sent a key engineer home; six hours later they had to bring him back, because only he knew how to get the database back up.

## Who should watch

Engineers and managers whose chaos programme has a tool but no momentum.

## Related Conf42 talks

- [Journey To Resilience](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) by Vilas Veeraraghavan at Conf42 Chaos Engineering 2020, Walmart's version of the same climb.
- [Chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) by Gunnar Grosch at Conf42 Chaos Engineering 2022.
- [Static stability using availability zones](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability) by Eduardo Janicas at Conf42 Cloud Native 2021.

[Watch the talk on YouTube](https://youtu.be/WGAogib0NZw).

## Watch the talk

[Chaos Engineering: Getting out of the Starting Blocks](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
