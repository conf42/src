# Conf42 Enterprise Software 2021: the JVM, understood from the inside

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/conf42-enterprise-software-2021-roundup

In short: Conf42 Enterprise Software 2021 roundup - understandability and on-call debugging, JVM warm-up and GC, testing, reactive Java, Kafka and live hacking

Conf42 Enterprise Software 2021 ran online on March 25, 2021, with 21 talks, and in practice it was a Java conference. The day was about understanding the software you already run: why it's hard to reason about, what the JVM is doing under you while it warms up and collects garbage, how to know whether your tests test anything, and when reactive and event-driven designs are worth the trouble. Everything ran on the JVM, from Kotlin and Groovy to a purely functional language.

Every talk is on the [Conf42 Enterprise Software 2021 event page](https://www.conf42.com/enterprise2021) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrC2XSOWkyyUkOWXMCnXmWiF).

## Can you understand what's running?

[Liran Haimovitch](https://www.conf42.com/Enterprise_Software_2021_Liran_Haimovitch_understandability_wrong), CTO and co-founder of Rookout, opened by separating understandability from complexity: how easily an engineer can grasp a system depends on complexity, readability and observability together, and teams usually fix the wrong one. [Tom Granot](https://www.conf42.com/Enterprise_Software_2021_Tom_Granot_on_call_developer) of Lightrun, a former SRE, followed an on-call Java developer through a bad night, with the goal stated in the title: get back to sleep as soon as possible, without redeploying to add yet another log line. [Ranjan Mohan and Silvia Siu Luo](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues) gave a practical tour of debugging JVM performance issues and the tools for each kind of symptom.

[Victor Rentea](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) took understandability to the human level with the perfect code review: the moment you join a team, programming stops being something you learn alone in your room.

## What the JVM does while you're not looking

[Frank Kriegl](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9) benchmarked the warm-up performance of HotSpot, GraalVM and OpenJ9, the number of iterations a JVM needs before method execution gets fast, and spent as much time on the pitfalls of writing a bad micro-benchmark as on the results. [Igor Braga](https://www.conf42.com/Enterprise_Software_2021_Igor_Braga_garbarge_collection) of IBM explained garbage collection from the basics up to the OpenJ9 GC algorithms and an advanced structure called double mapping. [Dmitry Vinnik](https://www.conf42.com/Enterprise_Software_2021_Dmitry_Vinnik_concurrency) of Facebook used open source Android projects to teach concurrency with CompletableFuture, on the premise that concurrency isn't optional anymore, it's already in your code.

## Do your tests test anything?

[Rafał Leszko](https://www.conf42.com/Enterprise_Software_2021_Rafa_Leszko_mutation_testing_pit) of Hazelcast made the case for mutation testing with PIT: deliberately change the code and see whether any test notices, because code coverage alone doesn't tell you. He opened with a history lesson: "even though mutation testing was discovered in 1971, it was not really used until 2012," Rafał Leszko said at Conf42 Enterprise Software 2021. [Catalin Tudose](https://www.conf42.com/Enterprise_Software_2021_Catalin_Tudose_bdd_junit_5_cucumber) of Luxoft showed behaviour-driven development with JUnit 5 and Cucumber, and [Jonathan Meek](https://www.conf42.com/Enterprise_Software_2021_Jonathan_Meek_junit_4_junit_5) of The Home Depot walked through migrating a Spring codebase from JUnit 4 to JUnit 5, noting that test frameworks are usually the last thing anyone upgrades.

## Reactive and event-driven, with a reality check

[Grace Jansen](https://www.conf42.com/Enterprise_Software_2021_Grace_Jansen_event_driven_world) of IBM used a coffee shop taking orders over HTTP to show why applications should be designed to react to an event-driven world. [Bogdan Sucaciu](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) of Deloitte Digital demystified event-driven architectures with Apache Kafka and supplied the reality check: only a couple of use cases really require them, mostly real-time analytics, fraud detection and sensor readings. [Nicolas Frankel](https://www.conf42.com/Enterprise_Software_2021_Nicolas_Frankel_imperative_reactive) of Hazelcast showed how to migrate an imperative application to reactive, starting from the four properties of the Reactive Manifesto, and [Rob Hedgpeth](https://www.conf42.com/Enterprise_Software_2021_Rob_Hedgpeth_relational_databases_r2dbc) of MariaDB brought relational databases along with R2DBC, the fully reactive connectivity specification.

## Patterns, languages and APIs on the JVM

[Mark Hendriks](https://www.conf42.com/Enterprise_Software_2021_Mark_Hendriks_dependency_injection_framework) of Ordina JTech built his own dependency injection framework, named the Injectinator in honour of Phineas and Ferb, to show how inversion of control really works. [Naresha K](https://www.conf42.com/Enterprise_Software_2021_Naresha_K_groovy_kotlin_good_practices) looked at how Groovy and Kotlin bake the advice of *Effective Java* into the language. [Yehonathan Sharvit](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming) of Cycognito presented data-oriented programming, treating data as a first-class citizen to cut system complexity, and [Abdu Códigos](https://www.conf42.com/Enterprise_Software_2021_Abdu_Cdigos_typesafe_web_development_eta) of Kulkul Technology made the case for pure functional programming on the JVM with Eta. [Phillip Krüger](https://www.conf42.com/Enterprise_Software_2021_Phillip_Krger_queryable_apis_microprofile_graphql) of Red Hat built an API with JAX-RS to show over-fetching and under-fetching, then converted it to MicroProfile GraphQL.

[Denys Makogon](https://www.conf42.com/Enterprise_Software_2021_Denys_Makogon_technology_the_best_country_for_observing_the_northern_lights) of Oracle had the most charming origin story of the day: a friend asked which country is best for seeing the northern lights, and a Java developer who is also a professional photographer answered with software.

## Security, live

[Brian Vermeer](https://www.conf42.com/Enterprise_Software_2021_Brian_Vermeer_live_hacking_breaking_java_app) of Snyk argued that security should be part of the development lifecycle like scalability and maintainability, then proved the point by breaking into a Java web app live, including a crafted zip file that writes outside its target directory.

## Sponsors and what came next

Thanks to gold sponsor [Rookout](https://www.rookout.com); silver sponsors [Hazelcast](https://hazelcast.com), [Kulkul Technology](https://kulkul.tech), [Lightrun](https://lightrun.com/), [Microsoft](https://www.microsoft.com/en-ie/), [Ordina](https://www.ordina.be/en/), [Red Hat](https://www.redhat.com/) and [Snyk](https://snyk.co/conf24); and media partners [AWS](https://aws.amazon.com/), [Inside Dev](https://inside.com/dev) and [Manning Publications](https://www.manning.com).

A month later the series moved up a layer with [Conf42 Cloud Native 2021](https://www.conf42.com/cloud2021), where several of the same speakers came back to talk about containers and Kubernetes.
