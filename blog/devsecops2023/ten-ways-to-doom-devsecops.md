# Ten ways organisations sabotage their own DevSecOps

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/ten-ways-to-doom-devsecops

In short: Gene Gotimer (Praeses) at Conf42 DevSecOps 2023 on ten organisational habits that doom a DevSecOps adoption, and the fix for each

DevSecOps transformations rarely die because of tooling. They die because the organisation gets in its own way. Gene Gotimer, DevOps Engineer at government contractor Praeses, has been through enough transformations to count the ways, and at Conf42 DevSecOps 2023 he listed ten habits that virtually guarantee failure from the start, each with what to do instead.

It's a quick, dense talk with no fluff, and most viewers will recognise at least three of their own employers in it.

## Dooms one to three: fake speed

**Slow onboarding.** If it takes days, weeks or months before a new hire contributes, it bores them, sets a slow pace and tells them how little you thought about their arrival. Have the laptop ready, the tools installed and the permissions granted, then pair, mob or ensemble with them, and practise that ahead of time.

**The pretend cloud.** Running your data centre in the cloud is not using the cloud. Of NIST's five essential characteristics, the one Gotimer sees missing most often is on-demand self-service. Put cloud resources behind a long ticketing and approval process, and executives get frustrated that the cloud didn't make anything faster, while the organisation is the thing stopping it.

**Pretend agile.** A top-down, standardised process is not agile, which is driven by self-organising teams. His line about it lands: "But you say we have a stand up for an hour every day." The sign you aren't agile is status meetings, status reports, status roll-ups and monthly summaries of all of them. Invite stakeholders to stand-ups or reviews instead.

## Doom four: the change control board

"Every production change must be approved by a group that has no idea what we do," Gene Gotimer said at Conf42 DevSecOps 2023, describing the change advisory board. You can't release several times a day if approval comes from a group that meets several times a month, and he cites the DORA research finding that such boards increase risk rather than reduce it.

The replacement is evidence. Show a disciplined process: pull request approvals, quality gates, least privilege, and infrastructure as code with immutable infrastructure, so it is always clear what is going to production.

## Dooms five to eight: culture

**Afraid to fail.** No failure means no learning. Protect psychological safety aggressively and ruthlessly, aim for a generative culture in Westrum's sense, constrain the blast radius of experiments, and be loud and public about what you learned, good or bad.

**Unchanging culture.** DevSecOps is a culture, not a set of tools, and it can't stop at the team boundary. Evangelise to other teams so they want what you have, and find a champion who keeps you out of trouble for doing things differently. His slide quote: "If you don't manage your culture, your culture will manage you."

**Unchanging policies.** Existing policies were usually written for monthly or yearly changes. Find out why a policy exists, then use automation to generate evidence that you meet its intent, instead of following it blindly or quietly ignoring it.

**Too many decision makers.** If many people are responsible for a decision, nobody is. Gotimer reaches for the Office Space scene with eight bosses, and notes this usually traces back to fear of failure. Find a champion and highlight early wins so someone wants to take the credit.

## Dooms nine and ten: numbers and hope

**Too many metrics.** Quoting Goodhart, a measure that becomes a target stops being a good measure. Too many metrics turn management into whack-a-mole. Pick one target metric, improve it, add process to protect it, then pick the next.

**Unrealistic expectations.** DevOps won't make problems vanish; it usually shines a light on them. You will need more discipline, not less, and you will fail more often, not less. Set realistic expectations and people can see steady progress.

## Who should watch?

Engineering managers, transformation leads and the engineers who keep explaining to them why the new pipeline didn't fix everything. It pairs well with any talk on tools, as the reason those tools stall.

## Related Conf42 talks

- Tanya Janca on [DevSecOps being more than pipelines](https://www.conf42.com/DevSecOps_2023_Tanya_Janca_more_than_pipelines), also at Conf42 DevSecOps 2023.
- Grzegorz Sztandera on [DevOpsSup, an extended DevOps approach in one competency-diverse team](https://www.conf42.com/DevSecOps_2023_Grzegorz_Sztandera_devopssup_extended_devops_one_team), same event.
- Christopher Harrison on [changing culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.

[Watch Gene Gotimer's talk](https://www.conf42.com/DevSecOps_2023_Gene_Gotimer_doom_devsecops)

[Watch the talk on YouTube](https://youtu.be/EkF-wapfsY0).

## Watch the talk

[Ten Ways to Doom Your DevSecOps](https://www.conf42.com/DevSecOps_2023_Gene_Gotimer_doom_devsecops) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
