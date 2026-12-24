# A 524 MB Java base image is a reliability problem, not a disk problem

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/tiny-java-containers-musl-and-native-image

In short: Dmitry Chuyko (BellSoft) at Conf42 Site Reliability Engineering 2021 on shrinking Java containers with Alpine musl builds and GraalVM native images

Pull the default `openjdk` image and you wait 28 seconds on a 100 Mbps link for 524 MB that your three-kilobyte Spring Boot app sits on top of. At Conf42 Site Reliability Engineering 2021, Dmitry Chuyko, Senior Performance Engineer at BellSoft, argues that the base image is where Java container reliability is won or lost, and walks through two roads to small ones: a JDK built for Alpine's musl libc, and GraalVM native images that start in a twentieth of a second.

It is a vendor talk in the sense that the examples use BellSoft's Liberica JDK and its Native Image Kit, but he says up front that the advice applies to any OpenJDK distribution.

## Why should an SRE care how big a base image is?

His iceberg picture of a Java container: scratch, an OS, OS packages, the JRE, libraries, a framework, and a tiny tip of business logic. A Spring Initializr sample compiles to a 37 MB fat jar, but the thin jar with the actual application code is 2.7 kB. Everything else is the iceberg.

Multiply the iceberg by the fleet. A quarter of a gigabyte per pull times 1,000 simultaneous deploys is a quarter of a terabyte on the wire, and that traffic lands on shared hardware, shared I/O limits and registry quotas that your neighbours also depend on. Smaller images make every deploy faster and the registry bill smaller. Docker Hub's rate limits from November 2020 made the point more painfully: he recommends a proxy, a mirror or a private registry you can get an SLA for.

## Is Alpine just a smaller Debian?

No, and that is the interesting part. Alpine Linux is built on musl libc and BusyBox, and the base image is 5.6 MB on disk (2.7 MB on the wire), smaller even than Google's distroless base. JEP 386 ported the JDK to musl in JDK 16, so the JVM no longer needs a glibc compatibility layer. BellSoft's `liberica-openjdk-alpine-musl` image for JDK 15 comes in at 107 MB on disk, and the pull took about 4 seconds.

> "So in 4 seconds on 100 megabytes network you get working OpenJDK in a container."

Dmitry Chuyko said that at Conf42 Site Reliability Engineering 2021, then spent a good part of the talk on why size alone is the wrong metric. The traps he demonstrated:

- **Stale images.** One slim JDK 8 image he compared was on 8u262 while another was on 8u282, about a year of security updates behind.
- **Missing tools.** The same image rejected `-XX:StartFlightRecording`: no JDK Flight Recorder, a free OpenJDK diagnostic that simply was not included.
- **Compressed `rt.jar`.** A JDK 8 image that compressed its standard library jars looked smaller on disk, but Spring PetClinic started in 6.81 s versus 6.03 s, a 12.6% penalty, and the double compression made the image bigger over the wire.
- **No debug symbols.** async-profiler on one image showed 85% of samples as an opaque `libjvm.so`; on an image with symbols shipped in the release build, you see the C2 compiler's internals by name.

> "The key here is having debug symbols."

The DIY route fails too: `apk add openjdk8` on stock Alpine gave him a `jcmd` that was not on the path and a stack trace instead of the JVM's uptime.

## What happened to Graal after JDK 16?

JDK 16 removed the experimental AOT compiler and the Graal JIT from OpenJDK (JDK-8255616). He is clear that this is not the end of Graal: JVMCI, the interface for Java-based compilers, still ships, and GraalVM development continues upstream. It only means nobody copies Graal's source into the OpenJDK repo any more. Oracle's GraalVM Enterprise Edition sits under OTN and Java SE subscription terms, while Community Edition is GPLv2 with the Classpath exception; Liberica Native Image Kit is built on Community Edition and adds Alpine musl and AArch64 targets.

## How small does a native image get?

He built Spring's `gs-rest-service` guide with Spring Native 0.10.3, either through Cloud Native Buildpacks (`BP_NATIVE_IMAGE=true` and `mvn spring-boot:build-image`) or by hand inside an Alpine container. The result: a 57 MB executable on a 5.6 MB Alpine base plus 7 MB of runtime libraries, starting in 0.055 seconds, with a further drop in PetClinic's memory footprint.

The trade-off he names honestly: a classic JVM container lets you update only the thin top layer, while a native image has to be shipped whole on every change, and you lose the standard JDK diagnostic tools. New nodes, on the other hand, pull far less.

## Who should watch

Anyone running Java on Kubernetes who has never looked at what their `FROM` line drags in. The talk is dense with real `docker` and `objdump` output, so it rewards watching with a terminal open.

Pair it with [Nicolas Frankel on migrating an app to Quarkus, Kotlin and GraalVM](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm), [Frank Kriegl comparing HotSpot, GraalVM and OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9), and, from the same conference, [Suraj Muraleedharan on the performance of container workloads](https://www.conf42.com/Site_Reliability_Engineering_2021_Suraj_Muraleedharan_performance_container_workloads).

[Watch Dmitry Chuyko's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Dmitry_Chuyko_chasing_the_grail)

[Watch the talk on YouTube](https://youtu.be/Tqxiq50Fb_w).

## Watch the talk

[Chasing the Grail](https://www.conf42.com/Site_Reliability_Engineering_2021_Dmitry_Chuyko_chasing_the_grail) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
