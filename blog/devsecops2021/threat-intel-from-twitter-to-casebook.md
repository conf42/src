# Let a script read

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/threat-intel-from-twitter-to-casebook

In short: Christopher Van Der Made (Cisco) at Conf42 DevSecOps 2021 on automating threat hunting by turning tweets and vendor blogs into enriched cases

There is more threat intelligence published every day than any security operations centre can read. At Conf42 DevSecOps 2021, Christopher Van Der Made, Developer Advocate for security at Cisco, showed Python scripts that pull indicators out of #opendir tweets and research blogs, check them against your own environment through the Cisco SecureX APIs, and only alert a human, at high priority, when a machine in your network actually touched one.

The tooling is Cisco's, and he says so up front, but the pattern ports to any platform with an enrichment API.

## Why automate the hunt?

He starts with the asymmetry. Attackers "can do a million attempts to hack you, but they only need one to succeed," Christopher Van Der Made said at Conf42 DevSecOps 2021. Defenders have to stop all of them, with analysts who are scarce and expensive. After five years as a consulting systems engineer, he says, he met few customers with a truly well-staffed SOC.

Threat hunting, in his framing, is proactive: form a hypothesis (say, a new malware campaign is hitting us), investigate its tools and techniques, then enrich and test it against your own data and global intelligence. That last step is the one machines are good at. He cites the Hunting Maturity Model from Sqrrl's threat hunting framework, where level 0 relies on automated alerts and little data collection and level 4 automates most of the successful analysis, and argues you can borrow level 4 habits without the full governance programme.

## The pyramid of pain decides what to automate

The pyramid of pain ranks indicators by how much it hurts an attacker when you find them. File hashes are trivial to change, which is why polymorphic malware exists; IP addresses and domain names are cheap too. Network and host artefacts start to annoy, tools more so, and tactics, techniques and procedures hurt most. His split: automate collection and blocking for the bottom four layers, and hand analysts bite-sized cases so they can spend their time on the top two.

## How SecureX does the plumbing

SecureX, which comes included with Cisco security products, is an aggregation layer, not a SIEM. "We don't gather data. We pull data when we need it, and we push data when we need it," Christopher Van Der Made said at Conf42 DevSecOps 2021. It queries local telemetry from products such as AMP and firewalls and global intelligence from Talos, and can push response actions like blocks.

Everything is described in CTIM, the Cisco Threat Intelligence Model: observables (domains, IPs, hashes), judgements and verdicts about them, and sightings. A target sighting is the one that matters, meaning a device in your organisation contacted the observable. The APIs follow the OpenAPI spec with OAuth2, and there are three ways in: the raw APIs, a low-to-no-code orchestrator, and relay modules for deeper integrations.

## The demo: #opendir to Webex

The first script watches the #opendir hashtag, where researchers post fresh malicious domains and IPs. On each run it fetches only tweets newer than the last seen ID, cleans them, sends the text to the Inspect API, which extracts observables (even defanged IPs) as CTIM, then enriches them. Every tweet with observables becomes a case in Casebook and a Webex Teams message; when there are target sightings, both get a high-priority tag. He tweeted a known-malicious domain before the session, and the live run picked it up and flagged it high priority because his demo environment had contacted that domain earlier.

The second script does the same for RSS feeds from Talos, Fortinet's FortiGuard and Palo Alto Networks' Unit 42, using the Python feedparser module and saved feed metadata so posts are not imported twice. It matters even for Cisco customers, he notes, because a blog about a zero-day can reveal a connection your product logged weeks before the block existed. A third outline routes MSSP events into ServiceNow, and closing the ticket triggers responses in SecureX. All the code is on his GitHub.

## Who should watch

SOC engineers and threat hunters who want a concrete starting point for automated enrichment, and anyone curious how indicator feeds become tickets. If you do not run Cisco gear, watch for the loop, not the product; he lists alternatives including CrowdStrike Falcon, Cortex XDR and TheHive.

## Related Conf42 talks

- Christopher Haller on [Atomic Red Team and emulating threat actors](https://www.conf42.com/Incident_Management_2023_Christopher_Haller_atomic_red_team_threat_actors) at Conf42 Incident Management 2023.
- Kennedy Torkura on [threat-informed defense](https://www.conf42.com/Cloud_Native_2024_Kennedy_Torkura_threat_informed_defense) at Conf42 Cloud Native 2024.
- Nader Zaveri and Brandan Schondorfer on [cloud metadata abuse by threat actors](https://www.conf42.com/Cloud_Native_2023_Nader_Zaveri_Brandan_Schondorfer_cloud_metadata_abuse_threat_actors) at Conf42 Cloud Native 2023.

[Watch Christopher Van Der Made's talk](https://www.conf42.com/DevSecOps_2021_Christopher_Van_Der_Made_automate_threat_hunting_workflows)

[Watch the talk on YouTube](https://youtu.be/NJOYKX4gAUg).

## Watch the talk

[Stay ahead of the game: automate your threat hunting workflows](https://www.conf42.com/DevSecOps_2021_Christopher_Van_Der_Made_automate_threat_hunting_workflows) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
