# Death by a Thousand Shadows: Caching and Cost-Cutting on AWS IoT Core

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Matia Rasetina](https://www.conf42.com/speaker_Matia_Rasetina) (Senior Software Engineer @ Elixirr Digital), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Matia_Rasetina_caching_aws_iot

## Abstract

Connecting a device to AWS IoT Core is trivial. Running fleets of devices at scale where bills and latency don’t spiral, that’s craft.

This session provides a playbook from a backend that reduced repeated shadow reads without a caching service like Redis. We’ll dig into cache-aside patterns using DynamoDB, warm Lambda execution environments and request-scoped payload reuse. We’ll also unpack what drives IoT Core’s cost: shadow operations, MQTT message size - including how one shadow document can bill as four messages and how to combat them. Takeaways will be production-level patterns, tradeoffs and a calculator mindset for your own IoT systems.

## How to cite this talk

Matia Rasetina, "Death by a Thousand Shadows: Caching and Cost-Cutting on AWS IoT Core", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Matia_Rasetina_caching_aws_iot
