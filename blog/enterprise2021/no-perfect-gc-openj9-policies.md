# There is no perfect garbage collector, only the right trade-off

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/no-perfect-gc-openj9-policies

In short: Igor Braga (IBM) at Conf42 Enterprise Software 2021 on OpenJ9's five GC policies, their barriers, and the double-mapping trick for big arrays

Every garbage collector is a bet between throughput and pause times, and the barriers that make concurrent collection safe are where the bill arrives. At Conf42 Enterprise Software 2021, Igor Braga, software developer at IBM working on Eclipse OpenJ9, walks through OpenJ9's five GC policies from the simplest stop-the-world collector to region-based ones, and ends with a virtual memory trick that made some array operations 30 times faster.

It starts gently and gets properly deep by the halfway mark. If you've only ever tuned `-Xmx`, this is a good evening's upgrade.

## What does a GC actually do?

Braga's definition has three jobs: allocate memory, work out what's live, and reclaim everything else. The upside is no manual `malloc`/`free` and no dangling pointers or double frees. The downside is extra CPU and memory, stop-the-world pauses, and little control over when memory comes back. A fun fact on the way: OpenJ9 started life as an embedded JVM for Java Micro Edition, which is why it's frugal with memory. It was open-sourced in 2017.

## Five policies, from stop-the-world to pauseless

- **optthruput**: parallel mark, sweep and optional compaction, all stop-the-world. The heap splits into a small object area and a large object area. Compaction fixes the swiss-cheese heap where there's free memory but no contiguous block big enough.
- **gencon**: generational copying, close to HotSpot's CMS. Nursery (allocate and survivor) is scavenged stop-the-world; tenured space is marked concurrently. That concurrency needs write barriers, and he walks through the object graph where a mutator moves a reference mid-mark and the collector would wrongly free a live object without one.
- **gencon concurrent scavenge**: the scavenge itself runs concurrently with two short pauses at the ends. The hard bit is a GC thread and a mutator racing to move the same object. The fix: both copy it unconditionally, then race to install the forwarding pointer, so the loser always finds a complete copy. He notes Shenandoah version 2 uses the same read barrier.
- **metronome**: incremental soft real-time. In each time window only 30% of the time goes to the GC. It uses a snapshot-at-the-beginning barrier, which keeps references alive before a store and so leaves more floating garbage.
- **balanced**: region-based and generational, close to G1, aiming for 1,000 to 2,000 regions. Partial GCs copy out the regions with the best return on investment, and a global mark phase refreshes their knowledge so fragmentation doesn't creep back.

## Do you put the cost on the mutator or the GC?

The recurring theme is that every barrier is a decision about who pays. In balanced, OpenJ9 uses an unconditional card-dirtying write barrier and makes the GC scan the cards, keeping application threads cheap. His summary of the whole field follows from that.

"no perfect GC that fits everything, all workloads," Igor Braga said at Conf42 Enterprise Software 2021.

If you don't care about pauses, a pure stop-the-world collector will always win on throughput because it carries no barrier overhead. If you only care about pauses, go pauseless. Balanced, G1 or gencon sit in between. And whatever the table says, try three or four policies on your actual workload.

## Arraylets and double mapping

The finale is the most fun. Region-based collectors split very large arrays into arraylets: a spine pointing at leaves, each filling a region. That's fine for Java code, but JNI critical APIs need a contiguous array, which used to mean copying the whole array out and back again. Expensive at hundreds of megabytes.

Double mapping uses the fact that physical memory is limited but 64-bit virtual address space is not. OpenJ9 maps the scattered leaves a second time into a contiguous virtual range backed by the same physical pages, and hands that address to JNI. Writes through either mapping show up in both, with no copying. That boosted array operations by 30 times. The catch: Linux and 64-bit only, which is why the team was working on an off-heap approach for large objects next.

## Who should watch

Java developers and SREs who want a mental model of what their GC flags trade off, and anyone comparing OpenJ9 with HotSpot (his mapping of gencon to CMS and balanced to G1 is a handy translation table). He also recommends `-verbose:gc` logs with the GCMV tool for visualising heap behaviour on OpenJ9.

## Related Conf42 talks

- Frank Kriegl on [warm-up performance of HotSpot, GraalVM and OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9) at the same event.
- Ranjan Mohan and Silvia Siu Luo on [debugging JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues), including high GC activity.
- Long Zhang on [chaos engineering for the JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm).

[Watch Igor Braga's talk](https://www.conf42.com/Enterprise_Software_2021_Igor_Braga_garbarge_collection)

[Watch the talk on YouTube](https://youtu.be/yAIb6GM3b5k).

## Watch the talk

[Demystifying Garbage Collection in Java](https://www.conf42.com/Enterprise_Software_2021_Igor_Braga_garbarge_collection) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
