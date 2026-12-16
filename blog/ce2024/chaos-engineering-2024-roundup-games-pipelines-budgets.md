# Conf42 Chaos Engineering 2024: game days, pipeline gates and getting the budget

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/ce2024/chaos-engineering-2024-roundup-games-pipelines-budgets

In short: The Conf42 Chaos Engineering 2024 roundup - 23 sessions on chaos games, chaos in CD pipelines, eBPF and AI for experiments, and selling chaos to the business.

[Conf42 Chaos Engineering 2024](https://www.conf42.com/ce2024) went out on February 15 with 23 sessions, and very few of them were about whether to break things on purpose. That argument was settled. The questions were how to make it routine (as a game, a pipeline gate or a self-service platform), how to aim experiments well, and how to get the people who sign budgets to pay for it. Speakers came from AWS, Harness, Capital One, Citi Bank, Salesforce, Toyota, Vodafone UK, Electrolux, Accenture, Nokia, Dojo, Virtusa and more.

## How do you make chaos a habit?

The best answer was to make it a game. [Long Zhang and Kristina Kondrashevich](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous) of Electrolux turned chaos engineering into capture the flag, with teams hunting injected faults in staging. [Gabor Gerencser](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games) of Vodafone UK runs war games that range from tabletop exercises to full environment drills, starting with something as simple as pulling a cable.

[Charles Akl](https://www.conf42.com/Chaos_Engineering_2024_Charles_Akl_citi_bank) of Citi Bank described a monthly production game day where the bank fails over and runs the day out of a single data centre, plus a role-play drill: "Wheels of misfortune is a very fun exercise," Charles Akl said at Conf42 Chaos Engineering 2024. Regulated banks breaking things on schedule is a useful counterexample for anyone who thinks their organisation is too cautious.

At enterprise scale the habit becomes a platform. [Jay Hankins](https://www.conf42.com/Chaos_Engineering_2024_Jay_Hankins_service_ownership_enterprise) of Salesforce explained how service ownership and the loss of SRE shell access turned chaos into a self-service platform that service teams run themselves.

## Should a chaos experiment block your deploy?

Harness brought the pipeline view. [Saranya Jena and Sarthak Jain](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines) put a chaos step inside a CD pipeline, where a low resilience score rolls the deploy back, and made the case for continuous validation over the occasional game day. [Neelanjan Manna and Sayan Mondal](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes) showed resilience probes scoring a pod-delete experiment, and [Matthew Schillerstrom](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response) of Harness paired chaos with feature flags: "you don't roll back, you just turn the flag off," Matthew Schillerstrom said at Conf42 Chaos Engineering 2024.

[Dhiraj Kumar Jain](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems) of AWS moved chaos earlier still, into the module a developer is writing, and insisted on randomness so an experiment does not collapse into another integration test asserting known outcomes.

## How do you aim an experiment?

[Gunnar Grosch](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) of AWS argued the hypothesis should come out of a resilience model of the system, not out of a brainstorm. [Indika Wimalasuriya](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI) of Virtusa handed an LLM the architecture diagram and let it draft the chaos plan, and [Francesco Sbaraglia and Michele Dodic](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf) of Accenture used eBPF so the kernel sees everything an experiment does across the estate.

AWS Fault Injection Service had two practical walkthroughs. [Kiranpreet Chawla](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps) started with one EC2 instance and one experiment, and [Bent Krause and Oliver Steenbuck](https://www.conf42.com/Chaos_Engineering_2024_Bent_Krause_Oliver_Steenbuck_chaos_cloud) showed a single pod in one Availability Zone failing exactly the way you would fear.

[Elad Leev](https://www.conf42.com/Chaos_Engineering_2024_Elad_Leev_pushing_streaming_platform) of Dojo told teams to benchmark their own streaming platform instead of trusting a vendor's Kafka numbers, with production-like machines and an accurate result as the goal rather than a flattering one. [Olumide Akinremi](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development) of Sabi brought it to the frontend: decide what can fail and how it should fail, so a profile that will not load hides the Follow button instead of breaking the page.

## Security chaos: is your stack really protecting you?

[David Lavezzo](https://www.conf42.com/Chaos_Engineering_2024_David_Lavezzo_security_fix_things) of Capital One made the case that a security stack is untested until you run an experiment against it, and that fixing what you find is easier when you make friends with the teams who own it. It is the most quotable talk of the event for anyone who has been told the firewall definitely blocks that.

## Who pays for chaos engineering?

Three talks dealt with money. [Andrew Benoit](https://www.conf42.com/Chaos_Engineering_2024_Andrew_Benoit_selling_company), a sales leader and go-to-market advisor, advised dropping the word chaos when you pitch it. [Kyle Shelton](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture) of Toyota sold it to a cautious organisation using a $5 million request for a duplicate test environment, and [Tejendra Bhandari](https://www.conf42.com/Chaos_Engineering_2024_Tejendra_Bhandari_multidomain_scenarios) of Nokia pushed teams to put a revenue number on every finding: "Then the most important part is conversion of these use cases into revenue," Tejendra Bhandari said at Conf42 Chaos Engineering 2024.

## The panel and the outliers

The [Chaos Engineering 2024 panel](https://www.conf42.com/Chaos_Engineering_2024__panel_discussion), moderated by a CNCF ambassador from Harness, brought together practitioners from the chaos engineering community to talk about how they got involved and where the practice is heading.

A few talks wandered pleasantly off-topic. [Eugene Lykov](https://www.conf42.com/Chaos_Engineering_2024_Eugene_Lykov_shaping_tomorrow_advancements) of Visionis modelled industrial gas compressors, where a planning bug is worth millions a year. [Ilya Sher](https://www.conf42.com/Chaos_Engineering_2024_Ilya_Sher_unix_shell) of Beame argued the Unix shell still talks like a telegraph and could do much better now, and [Opemipo Disu](https://www.conf42.com/Chaos_Engineering_2024_Opemipo_Disu_mightymeld_architecture_frontend) toured the architecture of MightyMeld, a visual React editor that writes to your code.

## Thanks to the sponsors

[SREday](https://www.sreday.com/) was the gold sponsor, with [StarterAI](https://www.starterai.dev/) as newsletter partner and media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com) and [80 Level](https://80.lv).

Every session is on the [Conf42 Chaos Engineering 2024 page](https://www.conf42.com/ce2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrBiqoQEo2ETSBiPGTAH52mP). The series returned a year later as [Conf42 Chaos Engineering 2025](https://www.conf42.com/ce2025).
