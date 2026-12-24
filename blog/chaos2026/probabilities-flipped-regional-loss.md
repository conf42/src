# Chaos engineering for losing a region, one data center at a time

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/probabilities-flipped-regional-loss

In short: Pavel Konnikov (Novacard) at Conf42 Chaos Engineering 2026 on a six-step game day ladder for losing a second zone, the control plane and the status page

Your chaos experiments probably cover losing one availability zone. At Conf42 Chaos Engineering 2026, [Pavel Konnikov](https://www.conf42.com/Chaos_Engineering_2026_Pavel_Konnikov_metro_center_regional), who leads IT development and the cloud platform at Novacard, a fintech on AWS, argues that is no longer the question. Recent outages took zones out one after another while the provider's management layer failed too, and he offers a ladder of six game days to rehearse exactly that.

## Why isn't a one-zone experiment enough anymore?

Konnikov starts with his own mistake. Around 2020, while he was at Alfa Bank Kazakhstan, core network equipment failed, and with procurement slow and a chip shortage on, there was no spare in the warehouse. Customers could not reach the bank remotely for a day. The data was fine, the systems were running. "And yes, we had a recovery plan. One paper." His rule from it: "A plan you can't execute is not a plan."

Then the timelines he walks through, from public status updates, hour by hour:

- **AWS in the UAE, March 2026:** one zone lost after a physical strike, a second about seventeen hours later. Elastic IPs were stuck in the dead zone for about thirteen hours, and after the second loss nothing could be launched anywhere in the region, even in the healthy zone.
- **Yandex Cloud, October 2026:** three data centers lost over about seventy-five hours. Limits appeared on new VMs, Kubernetes clusters and databases in the live zones, and for about thirty-eight hours you could not move Kubernetes masters or databases out of the dead zone.
- **Google Cloud London, October 2026:** no attack at all, one zone lost power for about six hours (one feed in maintenance, the generators did not start), and the other two zones degraded as well. One service had two of its three replicas in the dead zone.
- **AWS us-east-1, October 2025:** a DNS automation bug around DynamoDB meant about fourteen hours without launching new EC2 instances.

His summary of the pattern: "So the healthy zones was alive You just couldn't change anything in it."

## What are the seven failure modes to test?

From those post-mortems he lists seven things he thinks most chaos programs test none of: the control plane breaks first; hidden dependencies between zones and on S3, DynamoDB, IAM and DNS; quorums (you survive the first loss on two of three, the second kills you); data tied to a region; capacity everyone wants at the same time; automation and health checks that make the outage bigger; and a status page that arrives late (five hours in the UAE, two and a half in London). Each becomes a hypothesis, for example "we declare a disaster from our own signals" for the status page.

His hypothesis template is worth stealing: "Given zone A is lost and the control plane is read-only, we can still shift traffic and keep payments above ninety-five percent within 15 minutes." It names the failure, the real-world constraint, the business metric and the time. Drop any of them, he says, and the test passes and teaches you nothing.

## Do the probabilities really change?

He gives an illustration, not a forecast. If zones fail independently at 1% a year, losing all three is P cubed, one in a million. Add a common cause (his term is the beta factor) and the second term wins: with a rare natural event plus a small chance of attack, about 0.4% a year, or about 3% in a tense year, that becomes once in thirty years, not never. An attack is also sequential: the zone you moved to is the next target.

## How do you rehearse it without losing production?

You cannot switch off a provider, so you simulate how it looks from your side:

- **Control plane gone:** deny it with a service control policy or IAM policy that blocks creating instances or changing DNS and load balancers. What is running keeps running; your pipelines, secrets and Terraform state get access denied. The fix is static stability: everything needed to recover already exists.
- **Backups:** block access to your main backups and make the team restore a copy kept outside the provider, with separate credentials, into another region or cloud.
- **Capacity:** lower quotas to what you actually reserved.
- **Status page:** the facilitator hides it.

The ladder has six levels, each removing one assumption: a tabletop on paper, lose one zone, lose a second zone a few hours later, lose a zone with no control plane, restore from a copy outside the provider, then evacuate the region on a human decision with a timer from the first signal. Move on only when the last step got boring, and agree stop conditions first, with one person holding the stop button.

His level-two example: three replicas in three zones survive one loss, then everyone relaxes while running on two of three. In the UAE that window was about seventeen hours, and your game day shows whether it is enough for your team.

## Which numbers should you measure?

Six: time to detect, time to decide, real RTO, real RPO, how many steps came from the plan versus improvisation, and hidden dependencies found. He says time to decide is often the longest part, because everyone waits for a status page. If you only do one thing, "Measure your time to decide. Just that."

## Who should watch it?

SRE and platform teams that already survive a zone failure and wonder what is next, anyone who owns a DR plan nobody has run, and leaders who approve (or refuse) production game days. Konnikov cites a VMware 2024 report in which only thirteen percent of respondents said they could really orchestrate recovery in a disaster, and ends bluntly: when a company isn't ready to lose a region, "it's usually not the engineer's failure. It's a leadership failure."

[Watch the talk on YouTube](https://youtu.be/K5I9OX8kum0).

## Watch the talk

[The Probabilities Have Flipped: Chaos Engineering for Metro-Wide and Regional Data Center Loss](https://www.conf42.com/Chaos_Engineering_2026_Pavel_Konnikov_metro_center_regional) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
