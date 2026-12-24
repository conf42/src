# OpenJ9 warms up fastest, then HotSpot and GraalVM overtake it

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/openj9-warms-up-fastest-then-loses

In short: Frank Kriegl at Conf42 Enterprise Software 2021 on benchmarking JVM warm-up with JMH, and why OpenJ9 leads for the first few hundred runs only

Which JVM gets your code fast soonest? At Conf42 Enterprise Software 2021, Java developer Frank Kriegl benchmarked the warm-up of HotSpot, GraalVM and OpenJ9 on JDK 11 by solving the same sudoku millions of times. His answer: OpenJ9 reaches speed fastest, but only wins the race for the first few hundred iterations. After that HotSpot and GraalVM are faster.

He calls it a learner's journey, and it was his first public talk. It grew out of a research paper for his master's degree, and it is honest about what went wrong along the way, which is the most useful part.

## What does warm-up actually mean?

Kriegl defines warm-up as the number of iterations the JVM needs to speed up a method between its first and nth invocation by applying JIT optimisations. The baseline section is a compact refresher: Eden, survivor and tenured spaces; the tiered JIT in HotSpot (level 0 interpreting, C1 for levels 1 to 3, and C2 at level 4 once code turns hot after roughly 10,000 invocations); and the difference between JIT, which profiles and compiles selectively, and ahead-of-time compilation, which compiles everything up front.

## Writing a benchmark is the hard part

His first attempt was to reuse existing suites. SPECjvm2008 and DaCapo felt dated, not every benchmark ran on Java 11, and the output didn't suit further analysis. So he wrote his own, and promptly hit the classic trap.

"writing a good benchmark is not easy," Frank Kriegl said at Conf42 Enterprise Software 2021.

His example of a conceptual flaw: a loop that sums an array but never returns the result. The JIT notices, eliminates the work, and your timer starts reporting almost zero milliseconds. JMH (the Java Microbenchmark Harness) fixes most of this with Blackholes that consume results so dead-code elimination can't kick in. Since he wanted to measure warm-up rather than avoid it, he set JMH's warm-up iterations to zero.

## The setup

The workload became a sudoku backtracking solver, published on GitHub. Each run was 21,000 iterations in 20 forks (20 fresh JVMs, so no JIT state leaks between them), repeated in 12 runs on different days and times to smooth out noise from the virtual machine he ran on. That multiplies out to just over five million sudoku solves per JVM.

He left JVM flags mostly at defaults, to mimic a developer who just runs their code, with two exceptions. Garbage collection was switched off where possible with Epsilon, the no-op collector from JEP 318, and memory was pre-touched so the JVM claimed physical memory up front. GraalVM had no no-op collector in his version, so he set an oversized young generation that leaves no room for an old one. OpenJ9 on Linux has no pre-touch option at all.

## What did the numbers show?

On average, HotSpot and GraalVM settled around 0.4 ms per solve, GraalVM a touch faster, with OpenJ9 just behind at almost 0.5 ms. OpenJ9 in AOT mode beat OpenJ9 in JIT mode but was still slower on average than the other two.

The warm-up curves tell the more interesting story. OpenJ9 took about 150 iterations to go from 5 ms down to 0.5 ms; HotSpot needed around 700. During that early phase HotSpot was 4.6 times slower than OpenJ9. By about 600 iterations OpenJ9's curve sits above the other two and stays there. OpenJ9's AOT mode starts at full speed and stays flat, while JIT catches up after a few hundred runs.

He also left some mysteries open, which is refreshing. HotSpot and GraalVM both show a sudden drop around iteration 100; GraalVM has an unexplained bump between iterations 6,000 and 6,800; OpenJ9 shows recurring spikes. He tested whether the missing pre-touch explained the spikes by disabling it on the other two JVMs, and it didn't.

## JITWatch didn't show the cause

To see why warm-up happens, he loaded HotSpot's compilation log into JITWatch. It showed C1 and C2 compilations only after about 20 seconds, long after the curve had flattened. The terminal output from the print-compilation and print-inlining flags told a different story: early inlining decisions by C1, which the XML log omits. Those are the likely driver of the steep early decline.

## Who should watch

Developers new to JVM internals who want a worked example of JMH, and anyone choosing a JVM for short-lived processes where the first thousand calls matter more than steady state. The results are JDK 11 and late 2020, so treat the numbers as a method to copy rather than a verdict.

## Related Conf42 talks

- Igor Braga on [garbage collection in OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Igor_Braga_garbarge_collection) at the same event.
- Ranjan Mohan and Silvia Siu Luo on [debugging JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues).
- Nicolas Frankel on [moving an app to the cloud with Quarkus, Kotlin, Hazelcast and GraalVM](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm).

[Watch Frank Kriegl's talk](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9)

[Watch the talk on YouTube](https://youtu.be/KcEDAMHvpis).

## Watch the talk

[Benchmarking the Warm-Up Performance of HotSpot VM, GraalVM and OpenJ9 -- A Learner's Journey](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
