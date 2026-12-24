# Picking a country to see the northern lights, with Java as the data tool

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/northern-lights-java-streams-loom

In short: Denys Makogon (Oracle) at Conf42 Enterprise Software 2021 on using Java streams, the JDK HTTP client and Project Loom to find where aurora hunting pays off

A friend asks which country is best for seeing the northern lights. Most people would say Norway or Iceland. Denys Makogon, a principal member of technical staff in Oracle's Java Platform Group and an award-winning photographer, wrote a theory, pulled years of weather and solar data, and built the pipeline in plain JDK Java. His Conf42 Enterprise Software 2021 talk is about that pipeline, and why he chose Java and not Python.

He says up front it isn't packed with technical depth. It's a hobby project used as a guided tour of three JDK features: parallel streams, the HTTP client and Project Loom.

## What does the data look like?

Aurora visibility depends on three things nobody controls: season, latitude and weather. Denys combined historical weather forecasts from the Dark Sky API with solar activity and magnetic field data from the Helmholtz Centre in Potsdam.

Each country is represented by nine or more GPS locations. Each location gets hourly weather forecasts across the autumn, winter and spring nights, about 226 days, which by his count means at least 3,000 measures per location. The work is mostly independent per point, so it splits well, and both data sources come through HTTP REST APIs. That gave him a requirements list: sequences, reusable pipelines, parallelism, and non-blocking HTTP.

## Parallel streams, and when they are a waste

Streams (JDK 8) handle the pipeline: lazy intermediate operations such as mapping three-hour windows of peak magnetic disturbance, then filtering, with a terminal operation that triggers the work. Run in parallel, they use the common fork/join pool, sized by default at one less than the number of CPUs, or a custom pool you configure.

The useful part is his rule for when to parallelise. "We all know that runtime is fast. The only slow thing is your code," Denys Makogon said at Conf42 Enterprise Software 2021. Parallel pays off when the cost of processing one item outweighs the overhead of provisioning threads and the data splits efficiently. ArrayList and HashMap split well, because random access makes partitioning cheap. If partitioning takes longer than processing, you've just warmed the CPU. He adds that a stream only holds its own metadata, so memory only grows when a terminal operation collects the results.

## 55,000 HTTP calls and a cheaper way to wait

The weather side needed roughly 55k HTTP requests even after optimisation, each a chance to block a thread doing nothing. The HTTP client incubated in JDK 9 and finalised in JDK 11 supports sync and async calls, HTTP/1.1 and HTTP/2, reactive-streams bodies and builder-style requests.

Then Project Loom, which at the time was still on the way. Virtual threads make blocking cheap, so you can write simple synchronous code and let the scheduler handle the waiting. His practical advice: do the IO-bound data extraction on virtual threads first, then hand CPU-bound work to the fork/join pool, because the pool has far fewer OS threads than you can have virtual ones.

## Why not Python?

His answer is blunt: Python is slow and single-threaded, and much of its data science stack is C with a thin Python wrapper. Java can do the job with the JDK alone, and he points to Tribuo, Oracle's Java machine learning library, as a sign the ecosystem is growing. The country that won is shown on screen at the end. His real advice for the friend stays the same: pick the one you like and go.

## Who should watch

Java developers who've never reached for parallel streams or wondered what Loom would change for IO-heavy batch jobs, and anyone who likes seeing a hobby problem taken far too seriously. Data engineers fluent in Spark can skip the streams basics.

## Related Conf42 talks

- Frank Kriegl comparing [HotSpot, GraalVM and OpenJ9](https://www.conf42.com/Enterprise_Software_2021_Frank_Kriegl_hotspot_vm_graalvm_openj9), from the same event.
- Ranjan Mohan and Silvia Siu Luo on [JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues).
- Dmytro Hlotenko on [a serverless photography community](https://www.conf42.com/Machine_Learning_2025_Dmytro_Hlotenko_photography_community_serverless), for the photographers.

[Watch Denys Makogon's talk](https://www.conf42.com/Enterprise_Software_2021_Denys_Makogon_technology_the_best_country_for_observing_the_northern_lights)

[Watch the talk on YouTube](https://youtu.be/9r5_L0vpIPc).

## Watch the talk

[The technology behind "The Best Country for observing the Northern Lights”](https://www.conf42.com/Enterprise_Software_2021_Denys_Makogon_technology_the_best_country_for_observing_the_northern_lights) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
