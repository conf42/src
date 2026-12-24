# Streaming is batch plus the question of what to do with late data

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/late-data-correctness-vs-completion

In short: Ankit Virmani (Forbes Technology Council) at Conf42 Cloud Native 2024 on watermarks, triggers and the scaling settings that keep streaming pipelines healthy

An event that happened at 8am shows up in your pipeline after 11am. Do you count it? At Conf42 Cloud Native 2024, Ankit Virmani, a member of the Forbes Technology Council with about ten years in big data engineering, explains why that question is the whole difference between batch and streaming, and then lists the infrastructure and code settings that stop streaming pipelines from hanging, skewing or falling over.

The first half is a compact primer on the streaming vocabulary, with Apache Beam examples. The second half is a field-notes list. Both are short and dense.

## Why is streaming harder than batch?

Batch works on bounded data: a table or a file with a beginning and an end. Correctness means your business logic gives the right output for that input. Completion means you processed all 10,000 records, or you know that 4,000 failed on a schema issue.

Streaming has neither boundary. Data arrives out of order and late, because of network trouble or bandwidth between the source and the processor. So correctness becomes the business logic plus a policy for out-of-order data, and completion becomes a judgment call: is data that is 30 minutes late still worth processing? 40? Ankit calls this the dilemma between correctness and completion, and the rest of the vocabulary exists to manage it.

## Watermarks, triggers and accumulation, briefly

- **Event time** is when the thing happened (you pressed pause); **processing time** is when the pipeline saw it.
- **Windows** chop the stream into temporal chunks so you can group and aggregate, as you would in batch. Fixed, sliding and session windows are the usual shapes.
- **A watermark** is the notion of completeness: all input with event time below X has been processed. It is not perfect, so you still need a strategy for late arrivals.
- **Triggers** decide when a window's results are emitted: on event time, processing time or data.
- **Accumulation** decides whether successive results for a window build up (a running total) or replace each other.

His Beam example pulls it together: a fixed 60-second window, a trigger 60 seconds after processing time so late arrivals get a minute's grace, and discarding accumulation so you get the final result rather than a running sum. Three questions organise the whole design: what results are calculated, when in event time, and when in processing time they are materialised.

## Scaling a stream you can't pause

The considerations section is where the field experience shows. The point that sets the tone is vertical autoscaling in flight: a stream sometimes needs more memory on one machine rather than more machines, and you cannot stop the flow to resize. "It's running water, it's running data," as he put it.

The rest of the list:

- **Dynamic work rebalancing**, so idle workers take load off stragglers instead of letting skew build up.
- **Decouple window processing** from the other stream operations so each can scale on its own.
- **Resource hints**: tell the pipeline which steps need how much memory or GPU instead of leaning on autoscaling to guess.
- **Combine instead of group by** where you can, because group by shuffles far more data.
- **Right-size files** to between 100 MB and 1 GB per shard, depending on output size.
- **Keep sources and sinks in the same region** where possible.
- **Use type hints**, so Beam raises errors at pipeline construction instead of hours into a run.

## Never retry forever

The most quotable item comes with a customer story: a team whose default was to retry forever, and whose pipelines kept hanging as a result. Ankit Virmani said at Conf42 Cloud Native 2024: "Always have a time period or a retry count which returns an error and ideally sends the element to a dead letter queue after a particular number of retries, and you can always reprocess those dead letter queues later." It's the streaming version of a lesson every on-call engineer learns once: an operation without a timeout is an outage with a delayed start.

## Who should watch

Engineers moving from batch to streaming who want the vocabulary straight, and Beam or Dataflow users who want a checklist of settings to review. Seasoned stream processing people will know the concepts but may still pick up a setting or two.

## Related Conf42 talks

- Akshay Jain on [running an AWS streaming data pipeline at scale](https://www.conf42.com/Cloud_Native_2024_Akshay_Jain_aws_streaming_pipeline), at the same event.
- Mary Grygleski on [event streaming and processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar).
- Vamsi Pulusu on [modern streaming data pipelines](https://www.conf42.com/Kube_Native_2025_Vamsi_Pulusu_datapipeline_streaming_modern) at Conf42 Kube Native 2025.

[Watch Ankit Virmani's talk](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines)

[Watch the talk on YouTube](https://youtu.be/-OeCrQNpaYI).

## Watch the talk

[Designing streaming data pipelines: Best Practices and Considerations](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
