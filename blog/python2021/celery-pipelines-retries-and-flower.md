# Production Celery is a pipeline, a retry policy and a memory cap

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/celery-pipelines-retries-and-flower

In short: Vishrut Kohli (Grofers) at Conf42 Python 2021 on turning Celery into a production-ready task queue with pipelines, tuning, retries and monitoring

Getting a task onto a queue is the easy part; keeping the workers that consume it fast, honest and alive is where teams lose sleep. At Conf42 Python 2021, [Vishrut Kohli](https://www.conf42.com/Python_2021_Vishrut_Kohli_productionready_distributed_task_queue_system_celery_django_queing), Software Engineer at Grofers, walked through a Celery setup in five steps: build it as a pipeline, tune it, make it resilient, plan for the SOS moment, and monitor it. His definition of production-ready is four words: efficient, scalable, transparent, resilient.

It's a practical, config-level talk with a running e-commerce warehouse metaphor and, as promised on the agenda, bad jokes.

## Why put a queue in front of the database at all?

His opening story is a mall with an IoT sensor at the door that fires an API request per visitor and bumps a counter in the database. It works until he streams a football match, the crowd arrives, and concurrent requests time out on database locking. The counter comes out low. The fix is a task queue: the web server enqueues and returns 200, and the database consumes at its own pace. Real time becomes eventually consistent, which is fine when you only read the count once, at closing time.

On brokers he keeps it simple: RabbitMQ if you need several workers on different queues and persistence across shutdowns (at the cost of more setup and upkeep), Redis if you want a quick messaging system that's easy to run.

## One big task is worse than a pipeline of small ones

The warehouse has three jobs: picking, packing, delivery. One worker doing all three scales only by cloning the whole worker. Split into a pipeline of specialised tasks and you get three wins he lists: you can see the bottleneck and scale just that stage, each stage can run on hardware that suits it (more CPU here, more memory there), and retries restart from the last succeeded step instead of from the beginning. For a sale-day spike he prefers horizontal scaling, a second makeshift warehouse, since the load drops back afterwards.

## Measure first, then batch and pick the right pool

"It is always better to benchmark before moving to any further optimization because in my experience I have seen if we go by intuition, either we end up over optimizing the system or optimizing wrong parts of the architecture," Vishrut Kohli said at Conf42 Python 2021. In his load test the picking worker had far more queued tasks than any other stage, so that's where he started.

The tuning list:

- **Batching.** An order aggregator task chunks orders so one picker grabs ten at a time, cutting trips to the aisle (the database) tenfold. The trade-off: retries and failures now happen per batch, so one bad order retries all ten.
- **Split IO-bound from CPU-bound work.** Gevent or eventlet pools for tasks that wait on IO; the prefork pool, built on multiprocessing, for number crunching. It's the -P and -c flags on the worker command.
- **Use -Ofair** when task durations vary, so work goes to free workers rather than round robin. It costs some coordination but behaves far more predictably.
- **Ignore results you never read.** CELERY_IGNORE_RESULT saves calls to the result backend.

## Retries need backoff, jitter and late acks

Software errors are inevitable, as he quotes Sentry. Start with automatic retries and a circuit breaker (his example: five retries, then give up). With a 10-second interval, five linear retries give a downstream service about 50 seconds to recover; exponential backoff at 10, 20, 40, 80 and 160 seconds stretches that to 160. Turn on late acknowledgement so a task isn't marked done until a worker actually finishes it, which saves it when the worker dies mid-flight. Add retry jitter so two tasks that deadlocked don't retry in lockstep and deadlock again. Whatever still fails goes to a dead letter queue.

## When memory climbs and nobody owns the leak

His SOS step: check CPU and memory first. High memory that your own code can't explain is often a leak inside a C-based library. Celery's --max-tasks-per-child and --max-memory-per-child recycle the worker process once a threshold is hit, which clears it out without anyone finding the leak. For watching it all he uses Flower, which can purge queues, show acknowledgement rates, manage workers and expose an HTTP API to feed your own alerts, with the RabbitMQ admin panel as a broker-level alternative.

## Who should watch

Python and Django developers who already run Celery and want a checklist of the settings that matter, or anyone about to put their first background worker into production. If you've tuned prefetch and pools for years, it's a refresher.

## Related Conf42 talks

- Julien Jakubowski on [choosing the right messaging platform](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq) at Conf42 DevOps 2024.
- Francesco Tisiot on [event-driven applications with Apache Kafka](https://www.conf42.com/Python_2021_Francesco_Tisiot_Apache_Kafka_event_driven_applications_streaming_platform_data_streamin) at Conf42 Python 2021.
- Tamara Janina Fingerlin on [Apache Airflow pipeline frameworks](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) at Conf42 Python 2024.

[Watch the talk on YouTube](https://youtu.be/-Xgv4ZVWORg).

## Watch the talk

[To build a production-ready distributed task queue system with celery](https://www.conf42.com/Python_2021_Vishrut_Kohli_productionready_distributed_task_queue_system_celery_django_queing) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
