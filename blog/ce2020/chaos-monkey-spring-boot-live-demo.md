# Chaos Monkey for Spring Boot: one dependency, then break things

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/chaos-monkey-spring-boot-live-demo

In short: John Fletcher and Manuel Wessner (Codecentric AG) at Conf42 Chaos Engineering 2020 on chaos experiments for Spring Boot apps without installing anything

If your service runs on Spring Boot, your first chaos experiment is one Maven or Gradle dependency away. At Conf42 Chaos Engineering 2020, [John Fletcher and Manuel Wessner](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot), two maintainers of Chaos Monkey for Spring Boot at Codecentric AG, live-coded latency, exceptions and a downed database into a toy movie recommender, then fixed it with a fallback called Titanic.

It's mostly a live demo, with the usual live-demo honesty: one experiment fails before it starts because an old assault is still switched on. That's a feature of the talk, not a bug.

## What does the plugin actually attack?

The demo app has one REST endpoint that recommends a random movie from a database. Add the `chaos-monkey-spring-boot` dependency, activate the `chaos-monkey` Spring profile, enable it, and pick two things in `application.properties`:

- **Watchers**: which beans to hit, by annotation. Controllers, REST controllers, services, repositories and components.
- **Assaults**: what to do to them. Latency (by default a random one to three seconds, or a fixed range you set), exceptions, killing the app, and filling memory.

The assault level sets how often it fires. Level 1 hits every request; level 5 hits roughly one in five, chosen at random rather than every fifth. Point it at the service layer with a latency assault and the endpoint goes from milliseconds to two or three seconds, straight away.

Restarting the app for every experiment gets old fast, so the pair switch on Spring Boot Actuator. The `/actuator/chaosmonkey` endpoints let you enable, disable and reconfigure assaults at runtime from Postman or any HTTP client. Set an exception assault on the REST controller at level 2, and about every second request comes back as a 500 with a Chaos Monkey runtime exception.

## From clicking around to an experiment

Clicking in Postman is fun but it's not an experiment. For that they use the Chaos Toolkit, which has a Chaos Monkey for Spring Boot integration, so the experiment JSON can call the Actuator URL directly. The steady state hypothesis is concrete: a movie comes back in under a second with HTTP 200. The method enables Chaos Monkey, throws a `ConnectException` with the message `connection timed out` on every repository call to fake a dead database, and the rollback disables it again.

First run: steady state deviated, weakness found, no movies. The fix is a one-line fallback using Vavr's `Try` (the functional library under Resilience4j): if fetching a recommendation throws, return a movie everybody likes. Second run: steady state met with the database still down, and everyone gets Titanic. Arguably a weakness of a different kind.

For CI, they note the Chaos Toolkit didn't hand back a clean pass/fail exit code at the time, so they grep its output for the result and let grep supply the return code.

## Why a plugin and not a platform?

The project's history explains the design. It was started by their Codecentric colleague Benjamin Wilms, who was building circuit breakers and fallbacks and wanted to know whether they worked. Fletcher has seen that gap before.

"I've been, by the way, in various places where they're building this stuff, and nobody ever tested whether any of these things actually worked," John Fletcher said at Conf42 Chaos Engineering 2020.

Because it lives inside the app, there is nothing to install on servers and no permissions to ask for. You don't even need the dependency in your POM: the jar can go on the classpath from the command line, so production builds stay clean.

## What's new, and what was next

Recent additions covered runtime assaults scheduled by cron, for example `0 0 * * * *` with `killApplicationActive` to kill the app every hour, in the spirit of Netflix's original Chaos Monkey. The memory assault fills 5% of memory every second up to 95% and holds it for 40 seconds, to see how your app handles running out. They warn it's flaky, because different JVMs and Java versions garbage-collect differently.

The roadmap: assaults on outgoing HTTP calls through `RestTemplate` and `WebClient`, and working out what chaos means for reactive Spring applications.

## When the plugin isn't enough

The last stretch is a quick tour of the wider toolbox: `tc` with `netem` for kernel-level network delay, `stress` for CPU and memory load, Pumba for killing, pausing and delaying Docker containers (it can run as a DaemonSet on Kubernetes), KubeInvaders for shooting pods as Space Invaders aliens, Alibaba's ChaosBlade, and chaos-as-a-service platforms for teams that would rather click than memorise `tc` flags.

## Who should watch

Java and Spring developers who have Resilience4j or Hystrix-style fallbacks in production and have never seen them fire. It's a practical first chaos talk: no platform team, no tickets, about half an hour.

## Related Conf42 talks

- [Application-Level Chaos Engineering in JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm) by Long Zhang at Conf42 Chaos Engineering 2020, the research take on injecting exceptions inside the JVM.
- [Spring Boot Observability: Building Self-Healing Microservices for Modern SRE Practices](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Krishna_Rao_Vemula_spring_boot_observability) by Krishna Rao Vemula at Conf42 SRE 2025.
- [Chaos Engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) by Andrew Pruski at Conf42 Chaos Engineering 2020, which also plays KubeInvaders.

[Watch the talk on YouTube](https://youtu.be/H99jI1nwe0g).

## Watch the talk

[Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
