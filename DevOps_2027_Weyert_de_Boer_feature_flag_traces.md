# Your Feature Flag Changed. Did Your Traces Notice?

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Weyert de Boer](https://www.conf42.com/speaker_Weyert_de_Boer) (Full Stack Engineer @ FNZ), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Weyert_de_Boer_feature_flag_traces

## Abstract

Checkout errors spike, but the last deploy was hours ago. Could a feature flag have sent some requests down a different code path?

In a simulated incident using a small .NET service, I’ll show how to add OpenFeature evaluation details to OpenTelemetry traces. We’ll compare requests that received different variants, identify the affected path, turn the feature off, and check whether the error rate returns to baseline. You’ll leave with a pattern for connecting flag decisions to the traces your on-call team already uses, without putting customer identifiers in them.

## How to cite this talk

Weyert de Boer, "Your Feature Flag Changed. Did Your Traces Notice?", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Weyert_de_Boer_feature_flag_traces
