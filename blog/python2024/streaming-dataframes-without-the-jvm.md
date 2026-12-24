# Stream processing for Python developers, minus the JVM and the jar files

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/streaming-dataframes-without-the-jvm

In short: Tomas Neubauer (Quix) at Conf42 Python 2024 on Quix Streams: Pandas-style streaming DataFrames on Kafka, with no Flink or JVM in the loop.

Stateful stream processing has mostly meant Java, and Python teams have paid for it in jar files and socket hops. At Conf42 Python 2024, Tomas Neubauer, Founder and CTO of Quix, made the case for Quix Streams, an open-source library that puts a Pandas-like DataFrame API on top of Kafka, then live-coded a crash detector from his phone's accelerometer to show it.

## Where the idea came from

Before Quix, Neubauer led the team at McLaren that connected Formula 1 cars at the track to the factory. Each car produced roughly 20 million numerical values per minute, far too much to persist and query through a database in the middle, so the team moved to Kafka. That fixed the transport. The harder problem was people: the engineers who needed the data worked in Python and MATLAB, and the streaming world did not.

Tomas Neubauer said at Conf42 Python 2024: "streaming is traditionally Java based ecosystem and all the tools and frameworks and engines are built in Java, and as a result it's quite hostile to Python engineers."

## When do you need stream processing at all?

His test has two questions. Do you have a lot of data, so you want to filter, normalise, join or downsample before it lands in storage? Or do you need to react in seconds rather than minutes, hours or days, like an overheating reactor core or a food delivery two minutes out? One yes is enough. With five messages a day, he notes, you probably don't care.

## Two architectures, both with a catch

The first option is a broker client library, such as Confluent's Kafka client, plus your own orchestration on Kubernetes. It is elegant while you process one message at a time with no memory of the previous one. The moment you need state, you are solving one of the hardest problems in computing: keeping that state correct at scale and through hardware failures.

The second option is a full framework like Flink or Spark. Neubauer walks through a Flink job that counts words per chat room per hour. You hunt down the right connector jar (and the jar that jar depends on), you connect Flink to Kafka rather than your own code, and your Python word-count function gets registered with Flink, so every message travels between Java and Python over sockets. You also can't set a breakpoint in it, because it runs on some Flink node, not your laptop. He shows the exception he got from a correct Flink connector paired with the wrong Kafka client jar, which will look familiar to anyone who has lost an afternoon to classpaths.

The same job in Quix Streams fits on one page and runs in a single Python runtime. "I can just put a breakpoint in that method and debug it, see what's happening," he said.

## How Quix Streams is put together

The design is Python plus Kafka plus Kubernetes. Kafka handles replication and horizontal scale of the data. Your Python service runs as a Kubernetes StatefulSet backed by a persistent volume, with its state backed up to a changelog topic. More compute means more replicas; more throughput means more broker nodes. The library is built to behave in containers, including graceful shutdowns, and the API copies Pandas DataFrames on purpose, so batch muscle memory carries over to streams.

## The live demo: a crash detector in a few lines

The pipeline in Quix Cloud takes phone telemetry through a web gateway, converts the raw JSON into tabular rows, and hands them to a features service that Neubauer writes on screen in VS Code, inside a dev container that mirrors the deployed environment. Step by step he:

- filters to rows that carry accelerometer readings,
- converts the nanosecond epoch timestamp into a readable string,
- adds a column with the absolute acceleration across all three axes, so the phone's orientation stops mattering,
- and, because a single pothole on a bike shouldn't count as a crash, adds a hopping window of 2 seconds that emits every 250 milliseconds, summing the forces and keeping only the final row of each window.

Shaking the phone pushes the sum up four times a second, and the result goes to an output topic for a front end or API to consume.

## Who should watch

Python developers who have been told their streaming job must be written in Java or Flink SQL, and data teams who want windowed, stateful processing without a second runtime. It's a product talk from the company that builds the library, with a real demo rather than slides about one.

## Related Conf42 talks

- Tun Shwe, also of Quix, on [sketching algorithms for big data](https://www.conf42.com/Python_2024_Tun_Shwe_sketching_algorithms_big_data) at the same event.
- Francesco Tisiot on [event-driven applications with Apache Kafka and Python](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin).
- Anais Dotis-Georgiou on [Quix, Hugging Face and InfluxDB for anomaly detection](https://www.conf42.com/Machine_Learning_2024_Anais_DotisGeorgiou_quix_hugging_face).

[Watch Tomas Neubauer's talk](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data)

[Watch the talk on YouTube](https://youtu.be/u0HmjJZe8jk).

## Watch the talk

[Streaming DataFrames: A New Way to Process Streaming Data in Python](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
