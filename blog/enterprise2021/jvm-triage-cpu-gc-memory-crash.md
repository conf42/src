# Four ways a JVM misbehaves, and the tool to reach for each

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/jvm-triage-cpu-gc-memory-crash

In short: Ranjan Mohan and Silvia Siu Luo at Conf42 Enterprise Software 2021 on triaging JVM CPU hogs, GC storms, memory blow-ups and crashes

A slow Java service shows one of three symptoms: high CPU, high memory, or a crash. At Conf42 Enterprise Software 2021, Ranjan Mohan and Silvia Siu Luo reproduce four common JVM performance problems on purpose, then triage each with jstack, VisualVM, Java Flight Recorder with Mission Control, jmap and crash logs, ending with a decision table you can follow at 3am.

They are upfront about scope: this is triage, getting to the point where you know what to fix, not JVM tuning or the fix itself.

## A quick tour of JVM memory

Silvia opens with the layout: program counter, stacks of frames (local variables, operand stack, frame data with references to the constant pool and exception table), the native method stack, and the heap with young generation (Eden plus survivor spaces), old generation and metaspace. Then the collectors: Serial and Parallel (stop-the-world, single- and multi-threaded), CMS (concurrent mark and sweep, weak at preventing fragmentation) and G1 (equal-size regions, collecting the regions with the most garbage first).

## Scenario 1: one thread hogs the CPU

The test program runs three normal threads that sleep between iterations and one that increments a counter forever. Three jstack samples 30 seconds apart show the hog's CPU time pulling away each time. VisualVM shows the same story visually (one thread always running, the others sleeping), and so does a 60-second JFR recording in Mission Control.

## Scenario 2: the GC is the hog

Here the program creates 500 million small objects of about 16 bytes and keeps a fifth of them in a list. jstack shows a GC thread's CPU usage climbing and settling around 96%. Their charts of collection time make the minor vs major distinction concrete: minor GC time climbs steadily to about 5 seconds, while major GC stays near zero for the first half of the run and then climbs to 43 seconds as the old generation fills.

## Scenario 3: memory runs out

Ranjan generates a random string of 32 million characters and runs it with a 64 MB maximum heap.

"The JVM will just go boom," Ranjan Mohan said at Conf42 Enterprise Software 2021.

The tools: jmap to take a heap dump (an hprof file) and Eclipse Memory Analyzer to see which objects take the memory and which threads hold them; VisualVM to correlate live threads with memory spikes; JFR for memory and GC over time. The charts teach something too. Keep one string alive and memory rises, dips once the temporary garbage is collected, then stays flat. Create and drop strings in a loop and you get a sawtooth with peaks of different heights, which shows GC doesn't run the instant an object becomes unreachable.

They repeat one warning: a heap dump pauses every thread while the heap is copied to disk, so taking one in production costs availability.

## Scenario 4: the crash

The crash program reaches into `sun.misc.Unsafe` by reflection and writes to an invalid address. The result is a segmentation fault and a crash summary with four things: the reason (SIGSEGV), the Java version, whether a core dump was written, and where the error report lives. In the report, the crashing thread's stack trace points straight at the `Unsafe` call, and the list of running threads matters because another thread may have caused the bad state.

## The triage table

- **High memory**: check `-Xmx` against the expected load. If the load justifies it, raise it; otherwise take a heap dump, find the biggest objects and the threads referencing them, and go to that code.
- **High CPU**: first ask whether it's GC threads. If so, take the memory route, and consider a different collector (CMS to G1, for example). If not, get the hot thread's stack traces and optimise or deprioritise that path.
- **Crash**: read the crash summary and error report, including all threads at the time.

High GC activity has no row of its own because it always shows up as high memory or high CPU.

They also built an open-source library that collects the same diagnostics from inside the application, including a heap dump in a few lines of code when memory crosses a threshold. Their next step: make it collect only when needed (for example, when a thread passes 70% CPU), since the raw data can reach hundreds of megabytes in minutes.

## Who should watch

Java developers who have stared at an OutOfMemoryError and not known which tool to open first. Experienced JVM tuners will know the tools, but the decision table is worth stealing.

## Related Conf42 talks

- Igor Braga on [garbage collection in OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Igor_Braga_garbarge_collection) at the same event.
- Frank Kriegl on [benchmarking JVM warm-up](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9).
- Long Zhang on [chaos engineering for the JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm).

[Watch Ranjan Mohan and Silvia Siu Luo's talk](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues)

[Watch the talk on YouTube](https://youtu.be/DWBIDrAi4zo).

## Watch the talk

[Debugging JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
