# Conf42 Incident Management 2023: runbooks, LLMs and people who stop being heroes

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/incident-management-2023-roundup-people-in-the-loop

In short: The Conf42 Incident Management 2023 roundup - 10 talks on AI for runbooks and training, observability for LLM features, red teaming and on-call culture.

[Conf42 Incident Management 2023](https://www.conf42.com/im2023) went out on October 19 with 10 talks, and it landed right as generative AI was arriving in every on-call toolchain. Half the lineup asked what LLMs can do for incident response (write runbooks, train responders, pick what to automate) and one asked the reverse: how do you run an LLM feature in production without it becoming the incident? The other half was about people: who causes incidents, what developers should do during a breach, and why the on-call hero is a pattern to retire.

Speakers came from Honeycomb, Chronosphere, Shoreline.io, Uptime Labs, Payoneer, SimilarWeb, Strong Crypto Innovations, Sportingtech, NuWorks Interactive Labs, edamama and We Hack Purple.

## Can generative AI fix the runbook?

[Anurag Gupta](https://www.conf42.com/Incident_Management_2023_Anurag_Gupta_generative_ai_fix_runbooks) of Shoreline.io started from the complaint every on-call engineer has made: runbooks go stale, so teams escalate far more often than they should. His core problem with runbooks is that they don't actually run. Shoreline's answer is runbook automation that gathers diagnostics before a human touches the machine, with generative AI drafting and editing runbooks copilot-style, and fine-grained access control once those runbooks execute in a controlled environment.

[Joshua Arvin Lat and Sophie Soliven](https://www.conf42.com/Incident_Management_2023_Joshua_Arvin_Lat_Sophie_Soliven_automation_strategies) of NuWorks Interactive Labs and edamama took the strategy view: automate only the parts of a process that yield significant benefits, lean on existing tools rather than building from scratch, and use AI for automated remediation, simulation and training.

Training was the focus for gold sponsor Uptime Labs. [Mahdi Jelodari](https://www.conf42.com/Incident_Management_2023_Mahdi_Jelodari_it_training_generative_ai) showed the company's simulation platform, a gamified environment where engineers and managers practise incidents, people skills included, and how AI helps responders form better hypotheses, with the step-by-step reasoning on screen.

## How do you keep an LLM feature on call?

[Christine Yen](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms) of Honeycomb turned the question around. Building on LLMs feels like magic; maintaining the probabilistic code behind it is like building on any black box, so treat it with the tools you already trust: instrumentation, observability and SLOs, early in development. Her evidence is Honeycomb's own Query Assistant, released in May 2023 after about six weeks of development then another eight weeks of iteration, with SLOs setting a baseline at release to show whether each change moved the needle. The techniques are tool-agnostic, which makes this one of the more durable AI talks of 2023.

## What does the attacker know that your tools don't?

Silver sponsor Strong Crypto Innovations sent [Christopher Haller](https://www.conf42.com/Incident_Management_2023_Christopher_Haller_atomic_red_team_threat_actors), its offensive security practice lead, with a question for anyone paying for MDR: will your detections fire when it matters? He walked through the MITRE ATT&CK framework and Red Canary's Atomic Red Team project, which runs small, known attacker techniques so you can find the gaps between threat actor activity and what your tools detect. His numbers set the urgency: an average breakout time of 79 minutes and a 312% rise in attackers' use of remote monitoring and management tools.

[Tanya Janca](https://www.conf42.com/Incident_Management_2023_Tanya_Janca_incident_response_developers) of We Hack Purple covered the developer's role in a security incident: five things the security team needs from you, including not breaking the chain of custody, following need-to-know, spotting an incident in progress and not trying to be a hero. Security incidents, she argued, are the most expensive way to deal with a vulnerability.

## Who causes incidents, and what do you learn from them?

[Paige Cruz](https://www.conf42.com/Incident_Management_2023_Paige_Cruz_no_place_like_production) of Chronosphere told the day's best war story: three years on the pager before she caused her first production incident, with a logging improvement she had tested extensively locally. The retro walks the translation from Helm template to Kubernetes manifest, and the lesson is in the title. Some things only production can show you.

[Andre Carvalho](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports) of Sportingtech, an incident team lead, showed incident reports as a source of decisions: severity, MTTR, time to resolve and SLOs, visualised, then used for platform improvements and resource allocation. [Dor Amram](https://www.conf42.com/Incident_Management_2023_Dor_Amram_rise_crisis_growth_improvement) of SimilarWeb, a silver sponsor, made the team-growth case: a learning culture, guilds, reading your own system documentation, and design reviews before implementation as a way to spot the next storm early.

## Retire the on-call hero

[Einat Mahat](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) of Payoneer, on call since 2012 and a mentor to on-call engineers since 2016, closed with the culture talk. Good leadership gives engineers ownership of their services from inception to production; great leadership builds an on-call culture that supports them, with sidekicks, shared war stories and a team that works like a league rather than a single caped engineer. The superhero metaphor runs the whole talk, and it works better than it should.

## Thanks to the sponsors

[StormForge](https://www.stormforge.io/), [Teleport](https://goteleport.com/) and [Uptime Labs](https://uptimelabs.io/) were the gold sponsors, [Similarweb](https://www.similarweb.com/) and [Strong Crypto Innovations](https://www.strongcrypto.com/) silver, and [Steadybit](https://steadybit.com/) the startup sponsor, with [unpack.tech](https://www.unpack.tech/) as newsletter partner and media partners including [JetBrains](https://www.jetbrains.com), [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com) and [GDPRwise](https://gdprwise.eu/).

Every talk is on the [Conf42 Incident Management 2023 page](https://www.conf42.com/im2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrB44Zc1LD3Yrp1Uv2opzokS&si=9WZppv3SU0nwCQPJ). The series returned a year later as [Conf42 Incident Management 2024](https://www.conf42.com/im2024).
