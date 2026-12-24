# At 2am, let the AI write the status update

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/ai-cuts-incident-busywork-not-judgement

In short: Spiros Economakis (Mattermost) at Conf42 Incident Management 2024 on using GenAI to triage, write updates and draft postmortems so SREs can fix

Half of a bad incident is not fixing anything: it is writing the same update three ways for three audiences while the database burns. At Conf42 Incident Management 2024, Spiros Economakis, Director of Product Operations at Mattermost, who leads its infrastructure and customer reliability engineering teams, walked through a single 2am page and showed where generative AI takes that busywork off the on-call engineer: severity triage, internal and customer updates, log analysis and the postmortem draft.

The demo runs on Mattermost's own Playbooks and Copilot, so it is partly a product tour, but the workflow maps onto any incident tooling.

## Why is on-call so draining?

He starts where every on-call engineer lives: a page in the middle of the night that wrecks sleep and focus, then a burst of multitasking. Find the root cause, update internal teams, write customer updates, and do all of it while checking dashboards, logs and metrics, with support and customer success asking what is going on. His point is that incidents don't just stress people out; constant firefighting also slows innovation, because nobody is building.

## Walk through one incident

The scenario is a database CPU alert above 90% at 2am, delivered by PagerDuty, Opsgenie or whatever wakes you. His slides add his wife wondering which will crash first, the servers or him.

Step one is process, not AI. A predefined incident playbook in Mattermost opens a dedicated channel as the war room and loads a checklist, because communication is where incidents usually leak time.

Step two is severity. He feeds Mattermost Copilot the observability graphs, dashboard screenshots and data, and the model classifies the incident as severity 2 because of severe database performance problems, with a summary of the nature of the issue. That multimodal input, screenshots included, is the part worth noticing: the model works with what the responder already has on screen.

Steps three and four are updates. The same context produces an internal status update posted with a few clicks, then a customer-facing update generated from the team's own template. Writing both by hand, he notes, took time and left room for errors.

## Feed it more context as you investigate

As the investigation goes on, he adds service logs plus input from support and customer success. The AI combines it with the context it already has and highlights patterns a responder might miss in the first rush. "We were under stress, we were sleepy, right? We just woke up from our REM sleep," Spiros Economakis said at Conf42 Incident Management 2024, which is a fair summary of why a second pair of eyes that never sleeps helps.

## The postmortem starts as a draft, not a document

Once the issue is resolved, the AI generates a postmortem with a timeline of events, the evidence, how it was resolved and suggested action items. With many people talking in a thread, that summary saves hours of manual stitching. He is explicit about its limits: without human context, the postmortem is just an AI-generated summary, and in practice a lot more happened during the incident than the thread shows. It is a starting point for the team to edit together.

## Not an artificial SRE

His closing caveat is the most useful line in the talk. AI makes mistakes, and it is not an artificial SRE that does the work for you. What it does well is automate repetitive tasks in teams that, as he points out, often have no separate incident commander or communications lead. Engineers refine the suggestions and make the final decisions.

The takeaways come down to three: understand the problem faster through combined data and summaries, less multitasking because updates and summaries are automated, and less time managing the incident and more time fixing it.

## Who should watch

On-call SREs and incident leads at small teams where one person plays every role, and anyone designing an incident workflow in ChatOps tooling. It is short and concrete; those looking for evaluation data on AI triage accuracy will not find it here.

## Related Conf42 talks

- Spiros Economakis on [building a platform with self-serve powers using ChatOps](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_) at Conf42 Platform Engineering 2023.
- Makarand Gujarathi on [AI-assisted incident response](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_Makarand_Gujarathi_assisted_incident_response) at Conf42 SRE 2026.
- Einat Mahat on [effective on-call practices](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at Conf42 Incident Management 2023.

[Watch Spiros Economakis's talk](https://www.conf42.com/Incident_Management_2024_Spiros_Economakis_44_sre_ai_empowering)

[Watch the talk on YouTube](https://youtu.be/b1pWOoFgLEE).

## Watch the talk

[Empowering SRE teams and incident management with AI](https://www.conf42.com/Incident_Management_2024_Spiros_Economakis_44_sre_ai_empowering) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
