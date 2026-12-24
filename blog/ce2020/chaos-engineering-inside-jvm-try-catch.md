# Your catch blocks are a hypothesis. Test them in production

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2020/chaos-engineering-inside-jvm-try-catch

In short: Long Zhang (KTH Royal Institute of Technology) at Conf42 Chaos Engineering 2020 on injecting exceptions into running JVM code to find fragile try-catch blocks

Most chaos engineering kills machines. Long Zhang's research kills `try` blocks. At Conf42 Chaos Engineering 2020, [Long Zhang](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm), a PhD student in computer science at KTH Royal Institute of Technology, presented three research tools that inject exceptions into running Java code through bytecode instrumentation, so you can see which of your catch blocks actually recover and which only look like they do.

It's a research talk, and an unusually practical one: the papers, source code and experiment data are all public in the [Royal Chaos repository on GitHub](https://github.com/KTH/royal-chaos).

## Why aim chaos at exception handling?

Zhang starts from a research finding he cites: almost 90% of failures are somehow related to exception handling. Then he admits the relatable part: he often writes bad catch blocks himself, ones that catch the exception without giving the system a real way to recover. Catching an exception is not the same as recovering from it, and the catch block is the code path your tests are least likely to exercise.

Infrastructure-level chaos (killed regions, network latency, maxed-out CPU) tells you how the system copes. Application-level chaos tells you which line of your code coped badly.

## ChaosMachine: short-circuit the try block, live

The first tool, ChaosMachine, was published in IEEE Transactions on Software Engineering. It takes an idea from testing called short-circuit testing (throw an exception at the start of a `try` block so the whole block is skipped and the catch runs) and moves it into a production-like environment. No source code needed: a Java agent instruments the bytecode at runtime, with a monitoring sidecar and a perturbation injector per JVM, steered by a chaos controller.

Each try-catch block gets judged against four hypotheses:

- **Resilience**: the catch path behaves like the try path did without the exception.
- **Observability**: the exception causes a user-visible effect.
- **Debug**: the exception leaves an explicit message in the logs.
- **Silence**: none of the above. It fails, and neither users nor developers find out.

On ttorrent, a Java BitTorrent client, the experiment found 52 try-catch blocks, of which 27 were covered by the workload, 6 looked resilient and 3 were silent. Zhang frames this as falsification rather than verification: an abnormal behaviour is the useful result, because you learn something from it.

## TripleAgent: fault injection plus failure-oblivious computing

The second system, TripleAgent, combines monitoring, perturbation and failure-obliviousness. It injects exceptions at the start of methods that declare `throws`, then tries catching and ignoring the exception earlier in the call chain instead of letting it propagate to the developer's handler, and compares the two behaviours.

The perturbation points fall into three buckets: fragile (one exception crashes or wedges the system), sensitive (one is fine, a stream of them is not) and immune (the catch handles any number). In the ttorrent evaluation, TripleAgent identified 238 perturbation points whose resilience could be improved with failure-oblivious handling. Zhang is careful that these are suggestions for developers, not something to switch on blindly: "as a research prototype you can't directly use it in production. I think it's even more dangerous," Long Zhang said at Conf42 Chaos Engineering 2020.

The inspiration is a nice touch: Zhou Botong's ambidexterity technique from the novel *The Legend of the Condor Heroes*, attack with one hand and defend with the other, each hand training the other. Chaos engineering attacks, self-healing defends, and monitoring lets you score the fight.

## POBS: observability via the base image

The third idea fixes the obvious pain: the `java -javaagent` command line for these experiments is long and tedious. POBS (automatic observability for Dockerized Java applications) moves it into the base image. An empirical study of 1,952 Dockerfiles across 589 Java projects on GitHub found the most popular bases (Java 8 and OpenJDK 8 at the top), so POBS augments those with TripleAgent and the Glowroot monitoring dashboard. A developer changes one `FROM` line to the augmented image and gets monitoring plus switchable fault injection. Run a normal and an augmented container side by side and you have a built-in control group.

## Who should watch

Java engineers who own critical services and suspect their error handling is mostly empty catch blocks with good intentions, and anyone curious where chaos engineering research was heading beyond killing pods. The live demo is short; the ideas are the point.

## Related Conf42 talks

- [Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot) by John Fletcher and Manuel Wessner at Conf42 Chaos Engineering 2020, the practitioner's version of exception assaults on the JVM.
- [Debugging JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues) at Conf42 Enterprise Software 2021.
- [Risk-Driven Fault Injection: Security Chaos Engineering for the Fast & Furious](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection) by Kennedy Torkura at Conf42 Chaos Engineering 2021.

[Watch the talk on YouTube](https://youtu.be/B0zf4a9T8jo).

## Watch the talk

[Application-Level Chaos Engineering in JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm) at Conf42 Chaos Engineering 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
