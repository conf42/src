# Separation of duties is good security and a breeding ground for gaps

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/separation-of-duties-without-silos

In short: Saurabh Bangad (Google) at Conf42 SRE 2023 on keeping enterprise teams split by compliance rules from splitting on goals, metrics and change management

ISO 27001 tells you to separate duties so no single person or party makes a business-critical decision alone. It is good advice, and it is also how a bank ends up with developers, operators, security and audit all working on the same service with different goals and a grey no-man's-land between them. Saurabh Bangad, Technical Account Manager at Google Cloud, used his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Saurabh_Bangad_divided_responsibilities_united_devops__cultures) to argue you can keep the controls and still get the collaboration back, through SRE and DevOps culture rather than another reorg.

He calls it a short refresher for people in enterprises and large organizations, and it is: a compact checklist, no tooling demo.

## Why do split teams pull in opposite directions?

The usual way to separate duties is to let developers ship features and make operators responsible for maintenance and reliability. Developers get rewarded for velocity, operators for stability, fewer incidents and minimal outages. Those incentives are not aligned, and at enterprise scale it multiplies: different people own prod and non-prod, many applications talk to each other, and independent security and auditing teams each hold a piece of the decision.

Least-privilege policies add to it. Giving people only what they need is sound security, but it can make one party more powerful than another and quietly reduce collaboration.

## The grey areas are where the risk lives

Bangad's central picture is the wall between teams. Every responsibility that nobody documented or acknowledged is a gap, and he treats each one as a risk that can trigger at any point. Communication gaps also undo automation: when two parties share one workflow, human intervention becomes part of the normal path. He quotes Carla Geisser of Google SRE on exactly that, and cites Google internal data from 2011-2018 that roughly 70% of outages are due to changes in a live system. If changes are not coordinated, he says, an outage is close to certain.

Step zero is a blameless culture: postmortems that fix processes and systems, not people, psychological safety so people can ask questions and admit failures, and no celebration of heroism. "Short term it works well, but medium and long term heroism for celebration of heroism doesn't go anywhere," Bangad said at Conf42 SRE 2023.

## What does the fix look like?

His culture checklist has seven items: a sense of joint ownership and accountability, treating it as "our joint" problem because the teams' destinies are intertwined, agreed golden signals as core metrics, communication methods that work across teams, mutually agreed change management practices, rewarded continuous improvement, and revisiting all of it after every reorg or major change. That last one, he says, matters most in enterprises where reorgs are common.

On communication he is specific:

- **Bidirectional channels.** Shared Google Chat spaces or Slack channels with threaded discussion. Tickets and email are one-way and formal; keep them for tracking, not collaboration.
- **Joint artifacts.** Jointly owned documentation pages, shared roadmap items and common, reusable tooling, so documentation is not a set of islands.
- **Forums for changes.** Regular syncs where teams say what they will deploy and what impact upstream and downstream teams should expect.
- **Informal learning.** Lessons learned, TGIFs, brown bag sessions and shadowing, so one team spends time in the other's shoes.

## The "be careful" list

The best part is the cautions, because collaboration has its own failure modes: meetings with no outcomes that turn into toil, approvals that made sense before a reorg and now just slow things down, fancy but unnecessary tooling, no incentive to shrink the grey areas, and contradicting metrics. His maintenance window example is the one to remember: three dependent teams each take a different day, Monday, Wednesday and Friday, each window looks fine to its owner, and end users get three outages in one week.

## Who should watch

Engineers and managers in regulated enterprises where compliance dictates the org chart. If you already run shared SLOs across dev and ops, the cautions list is still worth the time.

## Related Conf42 talks

- Safeer CM and Garima Bajpai on [CI/CD as the overlay between SRE and DevOps](https://www.conf42.com/Site_Reliability_Engineering_2023_Safeer_CM_Garima_Bajpai_cicd_sre_devops_overlay) at Conf42 SRE 2023.
- Pranjal Deo on [a blameless postmortem culture](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless).
- Anais Urlichs on [cloud native security and SRE culture](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture).

[Watch the talk on YouTube](https://youtu.be/5ft35itbye0).

## Watch the talk

[Divided by responsibilities united by the DevOps and SRE cultures!](https://www.conf42.com/Site_Reliability_Engineering_2023_Saurabh_Bangad_divided_responsibilities_united_devops__cultures) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
