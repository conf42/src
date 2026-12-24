# Students monitor, teachers observe. Observability 101 with RisingWave

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/observability-101-generative-art-risingwave

In short: Ritvi Mishra (Major League Hacking) at Conf42 Observability 2023 on observability basics for newcomers, with a RisingWave and generative art project

A class monitor watches the room for a while; the teacher keeps observing even when she isn't trying to keep order. At Conf42 Observability 2023, Ritvi Mishra, a coach at Major League Hacking, used analogies like that one to explain observability to people with no production experience, then sketched a learning project that feeds click data from a generative art front end through the RisingWave streaming database and back into the art.

This is explicitly a 101. Ritvi says up front that it's for people coming from a non-production background, and that she is learning observability on the go herself. Experienced SREs can skip it; students and career changers are the audience.

## How do you explain observability to a non-engineer?

She starts with an intuition exercise: pause the video and write down the first word that comes to mind when you hear observability, then compare at the end. Then the analogies. A status page with a green all-systems-OK badge is not observability. Fast fashion is closer: brands correlate runway trends, social media, influencers, what customers browse and stitching lead times to push new clothes out in about three weeks. Lots of signals, constantly correlated (she notes it's not an environmentally friendly example).

And the classroom. "Students monitor, but teachers observe" is the line most likely to stick with the audience she's addressing.

## Where does the word come from?

From control theory: Rudolf E. Kálmán introduced observability in 1960 as a measure of how well a system's internal states can be inferred from its external outputs, the mathematical dual of controllability. For software she adds conditions: you can understand the inner workings and whatever unpredictable state the application got itself into purely by interrogating it with external tools, without shipping new code to do so. She also notes you don't always need it, for example in a monolith that isn't serving lots of users.

## Monitoring versus observability

"Observability is way more than just monitoring," Ritvi Mishra said at Conf42 Observability 2023. Her framing: monitoring tracks predefined metrics, where a metric is a single number with optional tags for grouping and searching. Observability is about being ready before the system reaches a state you couldn't predict, by collecting widely and correlating. She leans on the idea that every application has irreducible complexity, and the only question is whether the user, the application developer or the platform developer deals with it.

Her treatment of cardinality and dimensionality is the loosest part of the talk. She describes high-cardinality data as rare data; the more common definition is a field with many unique values, like user or request IDs. The conclusion lands in the right place, though: rich, high-dimensional telemetry is what lets you find patterns you didn't know to look for.

## Four steps and a streaming database

Her recipe for an observable system has four steps: instrumentation, data correlation, incident response, and AIOps (which she says she hasn't explored much). For correlation she likes a streaming database, and RisingWave in particular: open source, runs locally or in its then-beta cloud, ingests event streams and keeps materialized views fresh in real time. She points newcomers at the clickstream analysis example in its docs as a front-end observability starter.

## The generative art project

The project is presented as a block diagram rather than a demo (she estimates a full demo would take another 40 minutes). A React front end draws a small algorithmic spiral. Click events are instrumented and sent to RisingWave, which maintains a materialized view over them. Instead of an incident response stack, the correlated data is fed back into the art as an extra parameter, with new parameters generated separately for comparison. Start with one click, add more data, and watch how correlation changes the output. It's a toy, but a nicely visual way to see the pipeline end to end.

## Who should watch

Students, hackathon folks and anyone outside engineering who keeps hearing the word observability. If you already run production systems, try one of the related talks instead.

## Related Conf42 talks

- Zameer Fouzan on [OpenTelemetry tracing for beginners](https://www.conf42.com/Observability_2024_Zameer_Fouzan_opentelemetry_beginners_tracing) at Conf42 Observability 2024.
- Karin Wolok and Tim Spann on [NiFi, Kafka, RisingWave and Iceberg](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm) at Conf42 Python 2024.
- Pawel Piwosz on [observability for AWS Lambda](https://www.conf42.com/Observability_2023_Pawel_Piwosz_use_the_observability__luke) at the same event.

[Watch Ritvi Mishra's talk](https://www.conf42.com/Observability_2023_Ritvi_Mishra_generative_art_rising_wave)

[Watch the talk on YouTube](https://youtu.be/8bELc7axPPQ).

## Watch the talk

[Observability 101 using Generative art and Rising Wave](https://www.conf42.com/Observability_2023_Ritvi_Mishra_generative_art_rising_wave) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
