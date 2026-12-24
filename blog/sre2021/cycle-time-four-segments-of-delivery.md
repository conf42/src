# Measure the process, not the people - cycle time in four segments

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/cycle-time-four-segments-of-delivery

In short: Yishai Beeri (LinearB) at Conf42 Site Reliability Engineering 2021 on cycle time as the first engineering metric, split into coding, pickup, review, deploy

If you measure only one thing about your engineering process, Yishai Beeri, CTO of LinearB, wants it to be cycle time: how long a piece of work takes from the first line of code to running in production. At Conf42 Site Reliability Engineering 2021 he splits it into four segments (coding, pickup, review, deploy), explains what blows up each one, and argues that a metric on a dashboard is only the first step. The bigger gains come from flagging the specific pull request that is stuck, while it is stuck.

This is a vendor talk, and LinearB's product shows up in the numbers and the closing pitch, but the segment advice works with any tooling.

## Why not measure developers?

Because you get what you measure. Count lines of code, commits or pull requests and people optimise for those, and you build a Big Brother culture where developers feel stack ranked. Yishai Beeri said at Conf42 Site Reliability Engineering 2021: "Instead of focusing on individual metrics, instead of focusing on technical metrics like code lines, like commits, things that are easy to game and that don't really get you any benefit, you should be measuring the process."

The process view targets three productivity killers:

- **Context switches.** Reloading a task into your head is a real tax; he cites research putting it at 20 minutes or more to get back into something.
- **Work in progress.** Starting things is the fun part; finishing needs reviews, merges and deploys, so WIP piles up unless the team is deliberate.
- **Dead value.** Code that is merged but not deployed for hours, days or months. Nobody learns anything from it, and the more of it waits, the riskier the deploy.

Cycle time, familiar from the Accelerate book and the DORA metrics, captures all three.

## Coding: blame the requirements first

Coding runs from the first commit on a branch to opening the pull request. It's calendar time, not effort: two hours of coding followed by two days of negotiating a missing edge case with product is a two-day coding phase. His fixes are better requirements up front, chopping work into small standalone slices that can be reviewed, merged and deployed on their own, and refactoring the hairy parts of the codebase that make every change slow.

## Pickup: nothing happens here, so shrink it

Pickup is the wait between opening a pull request and someone starting to review it. It's pure waiting. Comments an hour or two after you wrote the code are cheap to address; comments after the weekend are not. Teams improve it with coordination, so nobody has to nag, and with deliberate context switching: do reviews at the start of the day, after lunch or after a meeting, when you've already switched context anyway.

## Review: done beats started

Review is the back and forth between author and reviewers until the merge. Long review times point to three things: a culture that values starting over finishing, a bottleneck of too few reviewers (add more, or relax the review requirements), or a change built the wrong way, which is cheaper to catch with a design check before the code is written than in the pull request.

## Deploy: kill the dead value

Here the remedies are well known: CI/CD, reliable and comprehensive tests, and small work items that are easy to test, deploy and roll back.

## What does a short cycle time buy?

Predictability, whatever your method; a shorter learning loop from production (did that change actually cut CPU or database load?); better team communication, which remote and hybrid work makes harder; lower WIP; fewer, cheaper context switches; and lower delivery risk. He mentions customers that get a typical change through in a day or less.

The numbers come from LinearB's customer base, so read them as vendor figures. The slides show average cycle time improving by 18.5% or more for 80% of organisations in the first month, rising to 48% by month four, and by 75% or more for half of them. A 75% cut, he notes, is a four times shorter cycle: one day instead of four.

## Why a dashboard isn't enough

A dashboard someone checks every two or three weeks is a lagging indicator: by the time it shows pickup is high, those pull requests are already late. And delays are not spread evenly; it's an 80/20 case where a few stuck changes drag the average. His progression is metrics, then insights, then action, then automation: alert the team in Slack, where they already work, when a specific pull request has waited past a threshold, say five or ten hours. That real-time nudge is the second big jump he says they see in customer data.

## Who should watch

Engineering managers starting to measure delivery who want a metric that won't poison the culture, and SREs who own the deploy end of the pipeline. If you already track DORA metrics, the segment breakdown and the pickup tips are the parts to steal.

## Related Conf42 talks

- Marco Coulter on [avoiding Goodhart's law with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels), from the same event.
- Josh Armitage on [lean product development and SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs), also at Conf42 Site Reliability Engineering 2021.
- Timo Pagel on [collecting and analysing software metrics](https://www.conf42.com/DevSecOps_2023_Timo_Pagel_metricca_software_metrics_collection_analysis).

[Watch Yishai Beeri's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Yishai_Beeri_Metric_Cycle_Time)

[Watch the talk on YouTube](https://youtu.be/N0Z-QRaBz1s).

## Watch the talk

[One Metric to Rule them All: Cycle Time](https://www.conf42.com/Site_Reliability_Engineering_2021_Yishai_Beeri_Metric_Cycle_Time) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
