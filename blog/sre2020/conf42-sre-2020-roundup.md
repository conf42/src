# Conf42 SRE 2020: own the product, break it on purpose

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/sre2020/conf42-sre-2020-roundup

In short: Conf42 Site Reliability Engineering 2020 roundup - service and product ownership, chaos and security chaos engineering, MLOps, bare metal and remote teams

Conf42 Site Reliability Engineering 2020 ran online on August 27, 2020, with ten talks, in the first summer when everybody's on-call rota was also a remote team. Two questions ran through the day. Who owns a service once it's split into dozens of smaller ones? And how do you learn how it fails before your users teach you? The answers came from Google, LightStep, Bloomberg, Verica, Cardinal Health and the chaos engineering crowd, with a detour into machine learning and bare metal.

Every talk is on the [Conf42 Site Reliability Engineering 2020 event page](https://www.conf42.com/sre2020) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrBwt4jpyTpSRYMh-MYxvXGB).

## Who owns this thing?

[Daniel "Spoons" Spoonhower](https://www.conf42.com/Site_Reliability_Engineering_2020_Daniel_Spoons_Spoonhower_service_ownership_distributed_tracing), CTO and co-founder of LightStep and an author of the book on distributed tracing, defined service ownership as making teams responsible for the delivery of their software, incident response and bug triage included. Ownership makes teams independent, but it comes with risks, so he started with the dull fix: consistent, centralised documentation per service, with tracing filling in what humans shouldn't have to keep up to date by hand.

[Nikolaus Rath](https://www.conf42.com/Site_Reliability_Engineering_2020_Nikolaus_Rath_application_product_ownership), a tech lead in Google's SRE organisation in London, described the opposite move. His team of 40 people across London and the US west coast, with at least two people on call at any time, supported around 200 executables by the end of 2019. They spent about 30% of their time on interrupts, 20% on service maintenance and 50% on project work. Splitting the product into smaller services made it scale, but it made it hard to translate a broken service into what users actually saw. So the team stopped supporting binaries and started supporting products: end-user workflows measured as critical user interactions, as close to the user as possible, whichever executables they touch.

## Chaos engineering as an SRE tool

[Mikolaj Pawlikowski](https://www.conf42.com/Site_Reliability_Engineering_2020_Mikolaj_Pawlikowski_sre_chaos_engineering) of Bloomberg LP, author of *Chaos Engineering: Site reliability through controlled disruption*, settled the question in his title with two demos. Pumba wraps the Linux traffic control utility to inject delay between containers at runtime, and PowerfulSeal runs chaos policies on Kubernetes to check that your SLOs hold and that breaches get detected. The point: chaos engineering works on anything, down to a single process on a single machine.

[Uma Mukkara](https://www.conf42.com/Site_Reliability_Engineering_2020_Uma_Mukkara_kubernetes_resilience_sre) of Chaos Native brought the cloud-native version, LitmusChaos, with more than 10,000 installations at the time and Argo workflows to run experiments in sequence or in parallel. His reason to bother was a ratio: "90% of resilience of your application really depends on the components that you are not developing or you don't own," Uma Mukkara said at Conf42 Site Reliability Engineering 2020.

## When the experiment is an attack

Security got two talks. [Aaron Rinehart and Jamie Dicken](https://www.conf42.com/Site_Reliability_Engineering_2020_Aaron_Rinehart_Jamie_Dicken_applied_security_resilient_distributed), of Verica and Cardinal Health, told how they brought security chaos engineering into their organisations: complexity sneaks into every system, the architecture diagram rarely matches what's in production, and the time to learn that is a calm afternoon, never the middle of an incident when people are worrying about blame. [Yury Nino](https://www.conf42.com/Site_Reliability_Engineering_2020_Yury_Nino_security_chaos_engineering_gamedays__experiments__cybera) of Aval Digital Labs ran the game-day version, treating cyberattacks as experiments and borrowing the samurai's virtues, discipline, precision and attention to detail, as the culture a security game day needs.

## Machines that learn, machines with no OS yet

Two talks stretched the definition of operations. [Ryan Dawson](https://www.conf42.com/Site_Reliability_Engineering_2020_Ryan_Dawson_machine_learning_in_production) of the Seldon open source team gave an introduction to MLOps for SREs: machine learning captures rules from data instead of codifying them, so the build, deploy and monitor loop looks different from DevOps, from data prep and training to rollout and monitoring for data drift and outliers. [Aman Parauliya](https://www.conf42.com/Site_Reliability_Engineering_2020_Aman_Parauliya_tinkerbell_provisionning_engine) of Infracloud went below the cloud with Tinkerbell, the bare metal provisioning engine from the Packet team, made of five microservices (Tink, Boots, Hegel, OSIE and PBnJ) driven by workflow templates.

## The humans behind the pager

[Amber Vanderburg](https://www.conf42.com/Site_Reliability_Engineering_2020_Amber_Vanderburg_remote_teams) of The PathWayz Group gave two talks on the people side. Building and leading remote teams came down to four pillars, from building the team through valuing it to retaining it, with separate personal and work channels and communication that is deliberate about the right message, audience, method and time. In [The Innovation Ninja](https://www.conf42.com/Site_Reliability_Engineering_2020_Amber_Vanderburg_innovation_ninja) she argued that creativity thrives with some constraints, and that innovation starts by naming which problem you're solving.

## Sponsors and what came next

Thanks to gold sponsors [Google](https://sre.google) and [Lightstep](https://lightstep.com), silver sponsors [Aval Digital Labs](https://www.adldigitallab.com), [Elastic](https://www.elastic.co), [MayaData](https://mayadata.io) and [The Pathwayz Group](https://www.thepathwayzgroup.com), and media partner [JetBrains](https://www.jetbrains.com).

Several of these threads, Litmus, security chaos and postmortem culture, carried straight on into [Conf42 Chaos Engineering 2021](https://www.conf42.com/ce2021).
