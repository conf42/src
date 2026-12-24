# Rate the ISP, not the IP - moving the perimeter to the attacker's side

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/rate-the-isp-not-the-ip

In short: Ramon Izaguirre Bilbao (Internet2.ai) at Conf42 DevSecOps 2024 on rating the ISPs that originate traffic, so defence starts at the attacker's network

An IP blocklist forgets: once a phishing server is cleaned up, its address goes back to being a good address. Ramon Izaguirre Bilbao, Founder and CEO of Internet2.ai, argued at Conf42 DevSecOps 2024 that the unit worth rating is the ISP network the traffic comes from, because a network keeps a history. His pitch is to add a second perimeter at the origin of the traffic, scored like a restaurant on a review site, on top of the defences at your own front door.

Honest scope first: this is a founder presenting his company's approach, and the ISP rating it describes is Internet2.ai's product. The idea is worth hearing on its own merits, and he keeps the commercials out of it.

## Why does defence at the destination keep losing?

Ramon Izaguirre Bilbao said at Conf42 DevSecOps 2024 that "if that was a race, we are not winning," pointing at well-funded organisations that still get breached. His framing: today we defend where the traffic lands, with firewalls and everything behind them. That is good, and not enough. Millions of attacks a day from every angle are like millions of people trying your doors and windows around the clock, so a breach becomes a matter of when. He quotes a CIO of a large organisation who now designs defences on the assumption that the enemy is already inside, which, as he puts it, "Really sounds a little bit Too much."

The root cause he names is cyber impunity. Attacks are close to free, attackers are anonymous, and cross-border law enforcement is so slow that consequences are rare. That is how script kiddies end up breaching organisations with millions in revenue: the return on attacking is very high because the cost is near zero.

## What does rating an ISP actually involve?

The comparison is eBay and Amazon: nobody would buy from a stranger online without seller ratings. Apply the same to the networks sending you traffic and you can say that traffic from this network is usually malicious and traffic from that one usually isn't.

The inputs he describes: probes distributed around the world that see malicious traffic, third-party reports on bad IP addresses mapped back to the ISP that owns them, and proprietary algorithms, all collected in real time. The key difference from IP reputation is memory. An ISP rating keeps the history of how a network behaved yesterday as well as today, and how many times it has been rated, which is the restaurant point: four stars from 1,542 reviews means more than five stars from two. The rating policy itself is set by AI with minimal human oversight, and the technique was patent pending at the time of the talk.

## And the obvious objection about proxies and chained hops?

He raises it himself: attackers chain through servers in several countries. His answer is that the chain can be followed back the same way it was built. The deterrence argument is that if the ISP an attacker connects to is watching and can raise a complaint in the attacker's own country, prosecution stops being an international legal puzzle, and a script kiddie "will think it twice" before going after a big target.

## How would you use it on Monday?

Three use cases:

- **Traffic monitoring**: ingest the ratings into your SIEM; he mentions a direct integration with Microsoft Sentinel that doesn't require changing the ingestion layer.
- **Operational limits**: a bank with a low risk appetite could let a user check a balance from a poorly rated ISP but restrict money transfers from it.
- **Risk assessment**: profile how many customers and employees connect from well or poorly rated ISPs, and decide what that exposure is worth.

He adds that the company works with the rated ISPs to help low-scoring networks improve, rather than just publishing a bad score. The football analogy closes it: nobody puts all eleven players on the goal line and waits; you defend in layers, starting in the other half. The stakes have moved past electrons and circuits: he recalls an NHS blood donation appeal in the UK, driven partly by a cyber attack on the health service.

## Who should watch

Security architects and SOC leads interested in threat intelligence beyond per-IP blocklists, and fraud teams thinking about network-level risk scoring. Expect a strategy argument and a product overview, not a technical deep look at the scoring model.

## Related Conf42 talks

- Thibault Koechlin (CrowdSec) on [crowd-sourced IP reputation and zero trust](https://www.conf42.com/Chaos_Engineering_2021_Thibault_Koechlin_crowd_power_internets_zero_trust_architecture) at Conf42 Chaos Engineering 2021.
- Andrey Slastenov (Gcore) on [IoT and 5G devices in DDoS attacks](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape) at Conf42 DevSecOps 2023.
- Gareth Emslie (Dynatrace) on [extending Microsoft Sentinel](https://www.conf42.com/DevOps_2026_Gareth_Emslie_sentinel_security_automation) at Conf42 DevOps 2026.

[Watch Ramon Izaguirre Bilbao's talk](https://www.conf42.com/DevSecOps_2024_Ramon_Izaguirre_Bilbao_rating_cybersecurity_power)

[Watch the talk on YouTube](https://youtu.be/8FZRHFqd3w4).

## Watch the talk

[Introducing the power of Rating in Cybersecurity](https://www.conf42.com/DevSecOps_2024_Ramon_Izaguirre_Bilbao_rating_cybersecurity_power) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
