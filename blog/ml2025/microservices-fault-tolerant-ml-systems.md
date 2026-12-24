# Split the ML monolith, but stop at four or five services

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/microservices-fault-tolerant-ml-systems

In short: Abhishek Walia of Confluent at Conf42 Machine Learning 2025 on microservices for ML systems, with communication patterns, deployment options and observability.

If your data processing, training, serving and inference all ship as one executable, a segfault anywhere takes down everything. At Conf42 Machine Learning 2025, Abhishek Walia of Confluent explains how to break ML systems into microservices for independent scaling and fault isolation, which communication and deployment patterns to use, and why you shouldn't decompose too far.

It's an engineer's talk, opinionated and practical, with the occasional aside from his home lab.

## What the monolith costs an ML team

Walia starts with the monolith. Everything goes into one deployable unit, so when one layer becomes a hotspot you scale the whole thing, and RAM and CPU are sized for the hungriest component. Fault isolation is close to zero. Microservices fix both: if inference needs more CPU and RAM, scale only inference.

He adds two less obvious benefits. Technology flexibility: rewrite only the API layer in Go, because Go is faster and easier to parallelise, without touching the Python training code. And deployment independence: each service gets its own CI/CD schedule, so refreshing the API doesn't redeploy training modules.

The costs are real too. Data consistency across service boundaries becomes your problem. In-process calls become TCP or gRPC calls with network overhead. Debugging means following one failure across six services in time order. It's not a free buffet, as he puts it.

## Pick the communication pattern for the data

Walia walks through four options. Direct REST or gRPC calls are simple with strong consistency; with gRPC over HTTP/2 you open a connection once and reuse it instead of building one per request. Event streaming suits the continuous, never-ending data many ML systems consume as model input. A shared data store with stateless instances works but leans hard on one service, so be careful. Message queues decouple services for asynchronous processing with independent scaling. His own preference is event streaming (this happened, here is the current state, update everywhere), while he stresses that the use case decides.

## Containers, serverless or a serving platform

For deployment, containers and Kubernetes handle networking, load balancing, ingress, scheduling, blue-green deployments and A/B tests in codified YAML, but Kubernetes is operationally demanding, so have someone who can debug DNS. (It's always DNS.) Serverless functions such as AWS Lambda and Google Cloud Functions remove infrastructure management entirely. Specialised serving platforms like KServe, formerly KFServing, and SageMaker are optimised for model serving. His advice: start with serverless, then consider specialised platforms, then container orchestration if you have to.

## Observability first, and don't over-decompose

Monitoring one monolithic process was easy; microservice sprawl isn't. Walia wants model performance metrics in Prometheus with Grafana on top, distributed tracing with Jaeger or Zipkin so a single trace ID follows an event through the services, plus centralised, time-ordered logging and resource tracking to find hotspots. On trends, he points to service meshes like Istio, deployed as sidecars, for zero-trust security and fault tolerance with little code, and to AI-driven orchestration as agent frameworks mature.

The takeaways are the bit to pin on the wall. Start with the service that gives the most gain for the least decomposition effort, roughly 80% of the benefit for 20% of the work, not the most painful one. Don't split one process into 15 services; start with four or five and add more only if needed. Measure after decomposing to see whether you've gone too far. His top three: identifying the right service, sound decomposition boundaries, and observability. Infrastructure modernisation and CI/CD-driven continuous evolution can come after.

## Who should watch

ML platform engineers and backend teams moving model serving out of a monolith. If you've already run microservices at scale, the ML-specific framing and decomposition advice are still worth the time.

## Related Conf42 talks

- Rajani Jayantha on [a decision framework for microservices versus monolith](https://www.conf42.com/Platform_Engineering_2025_Rajani_Jayantha_monolith_microservices_decision).
- Gangadharan Venkataraman on [developer-centric ML inference platforms on Kubernetes](https://www.conf42.com/Platform_Engineering_2025_Gangadharan_Venkataraman_inference_orchestration_kubernetes).
- Jim Dowling on [why the ML pipeline is a myth and what to build instead](https://www.conf42.com/Python_2023_Jim_Dowling_pipeline_myth_production_ml_systems_feature_training_inference_pipelines).

[Watch Abhishek Walia's talk](https://www.conf42.com/Machine_Learning_2025_Abhishek_Walia_microservices_practices_trends)

[Watch the talk on YouTube](https://youtu.be/da5aC8aIJfc).

## Watch the talk

[Harnessing Microservices for Scalable, Fault-Tolerant ML Systems: Trends, Challenges & Best Practices](https://www.conf42.com/Machine_Learning_2025_Abhishek_Walia_microservices_practices_trends) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
