# Conf42 Chaos Engineering 2020: practise being wrong, on purpose

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/conf42-chaos-engineering-2020-roundup

In short: Conf42 Chaos Engineering 2020 roundup - the first Conf42, in London - on adoption, JVM and SQL Server experiments, Kubernetes chaos and the humans in the loop

Conf42 Chaos Engineering 2020 was the very first Conf42: one day in London on January 23, 2020, with 11 talks. Its running argument was that the hard part of chaos engineering isn't breaking things. It's getting an organisation to want to know how it breaks, and treating every finding as a lesson rather than a blame. Speakers kept referring to each other's talks during the day, and the posts below follow those threads.

All the talks are on the [Conf42 Chaos Engineering 2020 event page](https://www.conf42.com/ce2020) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrD9gbDVOMwa2tAud9SfJjmk).

## Being wrong is the job

[Russ Miles](https://www.conf42.com/Chaos_Engineering_2020_Russ_Miles_how_to_be_wrong), CEO of ChaosIQ, opened by rewriting the vocabulary. Fire drills are a terrible analogy because they make you complacent. Don't say incident, say surprise. Every system is wrong, all the time, and blame points the wrong way. His reframe stuck with the rest of the day: "chaos engineering could be better phrased as deliberately practicing being wrong," Russ Miles said at Conf42 Chaos Engineering 2020. He also gave the business case in one number, about $100,000 for an hour of downtime for 95% of enterprise systems, and pointed sceptics of the speed-versus-reliability trade-off to the book *Accelerate*.

## How do you get an organisation to adopt it?

Three talks took on adoption from different sides. [Vilas Veeraraghavan](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption) of Walmart Labs described the ramp at Walmart scale: price every incident, do the observability and playbook homework first, gate experiments behind a five-level maturity model, and avoid vanity positions like a designated chaos practitioner. [Adrian Hornsby](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks) of AWS started with "don't call it chaos engineering", argued that good intentions fail where mechanisms (tool, adoption, audit) work, and recommended starting with a middle team, tracking MTTR, and having everyone write down their hypothesis before saying it out loud. [Joyce Lin](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos) of Postman asked who owns chaos. Her answer: whoever gets paged starts it, and testers are starting to automate the experiments SREs design.

[Luka Kladaric](https://www.conf42.com/Chaos_Engineering_2020_Luka_Kladaric_quality_software_hostile_environments) of Sekura supplied the cautionary tale: a startup in tech bankruptcy, with a ten-gigabyte monorepo and an hour and a half per deploy, rescued by a rebel infrastructure team over a year and a half. His conclusion was to stop calling it tech debt and budget sustainability work instead.

## Chaos inside the code and the database

The hands-on talks went below the infrastructure. [John Fletcher and Manuel Wessner](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot) of Codecentric AG live-coded Chaos Monkey for Spring Boot: latency and exception assaults on annotated beans, runtime control through Actuator, a Chaos Toolkit experiment that found a missing fallback (fixed with Titanic). [Long Zhang](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm) of KTH Royal Institute of Technology brought the research version, injecting exceptions through bytecode instrumentation with ChaosMachine, TripleAgent and POBS to sort try-catch blocks into resilient, fragile and silent ones.

[Andrew Pruski](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) of Channel Advisor showed that DBAs are natural chaos engineers. Stopping the primary of an Always On availability group failed over once, then failed, because of the clustered role's default limit of one failure in six hours. He found the same setting on some of his production instances. Then he played KubeInvaders against SQL Server pods.

## Kubernetes, the cloud-native way

[Uma Mukkara](https://www.conf42.com/Chaos_Engineering_2020_Uma_Mukkara_cloud_native) of Chaos Native argued that if you deploy with YAML, chaos should be YAML too, reviewed through GitOps. Litmus models it as ChaosExperiment, ChaosEngine and ChaosResult custom resources, with pluggable libraries like Pumba and PowerfulSeal and a Chaos Hub where developers publish application-specific experiments for SREs. He pointed to Pruski's demo to make the point: pods coming back doesn't prove SQL Server works.

## The humans in the loop

The day ended where it kept heading. [Yury Nino](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture) of Aval Digital Labs found that 60% of the 45 engineers she surveyed in Colombia had never written a postmortem. Her answer: chaos game days, which end with a postmortem by design, plus Gaveta, a tool to cut down the 90 days a game day can take to plan. [Matty Stratton](https://www.conf42.com/Chaos_Engineering_2020_Matty_Stratton_psychology) of PagerDuty closed on the psychology of it all: say contributing factor rather than root cause, mind how people perceive the word chaos, don't use game days to put people under stress, and "never surprise anybody with your chaos experiment." Behind every graph, he reminded the room, there are people.

## Sponsors and what came next

Thanks to gold sponsors [PagerDuty](https://www.pagerduty.com/) and [ChaosIQ](https://chaosiq.io), who also each had a speaker on stage.

The series came back as [Conf42 Chaos Engineering 2021](https://www.conf42.com/ce2021) and has run every year since. Hopefully without fire drills.
