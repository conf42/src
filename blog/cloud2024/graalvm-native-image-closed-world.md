# GraalVM native image takes 6.6 seconds down to 0.8, at a price

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/graalvm-native-image-closed-world

In short: Gregorio Palama (Lutech) at Conf42 Cloud Native 2024 on compiling a Spring Boot service with GraalVM native image, and the reflection traps

A Spring Boot app with one endpoint started in 6.6 seconds on the JVM and in 0.8 seconds as a GraalVM native executable. Gregorio Palama, Senior Cloud Engineer and DevOps at Lutech, ran that comparison live at Conf42 Cloud Native 2024, then spent the second half on what the speedup costs you: slow builds, a closed-world assumption that hates reflection, and libraries that aren't ready.

The framing is Sergio Leone's The Good, the Bad and the Ugly, with each character delivering a line about memory footprints. It works better than it has any right to.

## Why would a microservice care about startup time?

He starts from the cloud native pitch the big three providers all publish: scalability, lower cost, higher availability. For JVM services that boils down to three targets: a smaller memory footprint, less CPU and faster startup. Less memory means more replicas per node. Faster startup means a new replica serves users almost immediately, so you can run fewer of them and still scale out under load.

The demo is deliberately tiny: Spring Boot, one controller, one GET endpoint returning a greeting. No services, no repositories. Even that took six-odd seconds to come up on HotSpot, most of it Spring building its bean definitions at startup.

## What does native image actually do differently?

A good chunk of the talk is a clear tour of the JVM's tiered compilation: the interpreter (slow, collects profiling data), the C1 JIT (kicks in for frequently executed code, fast warmup), and C2 (optimises hot code past certain thresholds for peak performance). GraalVM swaps C2 for the Graal compiler, written in Java and plugged in through JVMCI, with extra optimisations such as removing unnecessary heap allocations.

Native image is the other path: ahead-of-time compilation. Your code, its libraries and the JDK go through a loop of points-to analysis, running initialisations and heap snapshotting until a pass adds nothing new. Substrate VM, also written in Java, gets compiled in to provide garbage collection and thread management. The output is a platform executable with the code in its text section and a pre-built image heap in its data section. Spring's AOT plugin pre-generates the bean definitions that would otherwise eat those 6.6 seconds, so the snapshot already contains an initialised application.

Result: 0.8 seconds to start, and a smaller resident set (modest on a hello-world, as he admits).

## Where does it bite?

The closed-world assumption. The compiler never runs your app, so anything it can't prove reachable by static analysis is left out of the binary. Reflection and dynamic proxies are the usual victims. The build succeeds; the error comes at runtime, when the code reaches a class nobody told the compiler about.

He showed the metadata that saves you: a second demo with a record DTO and a POST endpoint, and the generated reflect config telling native image to keep the DTO's declared fields, constructor and accessor. Libraries ship their own reachability metadata, and where they don't, the GraalVM team works with library authors to add it.

The other drawbacks on his list:

- Native builds take far longer and need more resources than generating bytecode. He paused the recording for the build; the JVM build didn't need it.
- Some dependencies drag in things you must exclude by hand, such as two logging implementations fighting behind one facade.
- AspectJ's load-time weaving relies on agents, which native image doesn't support.
- Shaded libraries, with their renamed packages, don't play well; use the unshaded ones.

## What is the advice?

Use the tracing agent: run the app on the JVM with the agent attached, drive it with end-to-end tests, and it writes the config files for you. "Just use the tracing agent because it does all the job for us," Gregorio Palama said at Conf42 Cloud Native 2024. Then test the native executable itself, because a binary that compiled is not a binary that has every class it needs.

Spring Boot is only the example. "Everything that we've seen with the demo application using spring is exactly the same and is valid for every microservices framework built with a language on the JVM," he said, pointing at Quarkus's native guide as well.

## Who should watch?

Java developers who have heard native image is fast and want the mental model before trying it, and platform teams wondering why their JVM pods need so much headroom. It is an introduction with a live demo, not a production migration story; the Leone quotes are a bonus.

## Related Conf42 talks

- Frank Kriegl comparing [HotSpot, GraalVM and OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9).
- Nicolas Frankel on [migrating an app to the cloud with Quarkus, Kotlin and GraalVM](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm).
- Krishna Rao Vemula on [Spring Boot observability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Krishna_Rao_Vemula_spring_boot_observability).

[Watch Gregorio Palama's talk](https://www.conf42.com/Cloud_Native_2024_Gregorio_Palama_good_bad_native)

[Watch the talk on YouTube](https://youtu.be/HMME5H4VH2Y).

## Watch the talk

[The good, the bad, the native](https://www.conf42.com/Cloud_Native_2024_Gregorio_Palama_good_bad_native) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
