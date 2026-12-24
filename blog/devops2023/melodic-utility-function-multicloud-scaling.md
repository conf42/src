# Tell Melodic your deadline and budget, and it picks the cloud machines

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/melodic-utility-function-multicloud-scaling

In short: Maciej Riedl (7bulls.com) at Conf42 DevOps 2023 on Melodic and Morphemic, open-source multi-cloud deployment that reconfigures apps from live metrics

Most autoscalers react to CPU. Melodic reacts to whether your job will finish on time and what it costs. Maciej Riedl, Software Developer at 7bulls.com, demoed the open-source platform at Conf42 DevOps 2023: you describe the application and its constraints once, in a cloud-agnostic model, and Melodic solves for the cheapest set of machines across providers that meets them, then keeps re-solving as metrics arrive. Its extension, Morphemic, adds forecasting so the reconfiguration can happen before the load shows up.

One note on scope: despite the serverless in the title, the demo deploys virtual machines for a Spark workload. The ideas, constraint solving and a utility function over live metrics, are the point.

## What do you give it?

Cloud credentials (the demo has AWS plus an OpenStack cloud at the University of Oslo) and a model of the application written in CAMEL, a cloud-agnostic modelling language. The model holds the components, hardware requirements as ranges rather than hard-coded values (minimum and maximum RAM, for instance), custom variables, and the metrics to collect. There is a drag-and-drop CAMEL Designer for people who'd rather not write it by hand. Upload, pick the credentials, press the big green button.

## What happens after the green button?

The deployment view shows five steps, and he walks through the main ones:

1. **Fetching offers.** Melodic asks each cloud provider what machines and operating systems it offers.
2. **Generating the constraint problem** from the limits in the CAMEL model.
3. **Reasoning.** A solver finds concrete values for the variables that maximise a utility function.
4. **Deploying.** Machines are started, software such as Java installed, and metric collection wired up.

"Best" is whatever you define. The utility function can be far more elaborate than a price-to-performance ratio, and there is a graphical tool for building custom ones. With no metrics yet, the first solution is minimal: one master, one worker.

## The demo: 576 computations in 60 minutes

The test application is Genome, which Riedl described as a real-case scenario built with the University of Bialystok: feature selection over large genomic and genetic data sets, an exhaustive search over tuples that is expensive but easy to parallelise. A Spark master schedules the jobs, and Melodic decides how many workers there should be.

The run starts with 576 computations and a CAMEL constraint that they all finish within 60 minutes, at the lowest cost. Grafana shows six application metrics, including time left and estimated time. With one worker, estimated time is above time left, so Melodic reconfigures on its own, running the same reasoning and deploying steps with real data this time. Worker cardinality goes from one to two, estimated time drops below time left, and the indicator turns green. The master stays at one, the limit set in the model. Riedl's point, as he said at Conf42 DevOps 2023: "So you can see I haven't interfered with the application at all from the moment I started it."

The same loop can scale down: if the job is running far ahead of the deadline, a worker can be stopped to save money.

## Morphemic adds forecasting

Morphemic, the extension, brings a forecasting module. A larger Genome run, almost 800 simulations over seven to eight hours, shows predicted metric values from several time-series models: ARIMA, TFT, N-BEATS, CNN and Prophet, combined by an ensemble because some single models are not very accurate. The value is proactive scaling: if requests always climb after 5 p.m., the platform learns that and adds nodes before the spike. Also in development, he said, is changing the architecture itself, for example moving a component from CPU to GPU nodes.

## Who should watch

Teams running batch or scientific workloads with deadlines across more than one cloud, and anyone curious about deployment as an optimisation problem rather than a rule-based autoscaler. The talk shows the dashboards and the loop, not the CAMEL model in depth.

## Related Conf42 talks

- Adrienne Tacke on [multicloud clusters](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters) at Conf42 Cloud Native 2021.
- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.
- Efi Merdler-Kravitz on [CI/CD for serverless](https://www.conf42.com/Cloud_Native_2021_Efi_MerdlerKravitz_cicd_serverless) at Conf42 Cloud Native 2021.

[Watch Maciej Riedl's talk](https://www.conf42.com/DevOps_2023_Maciej_Riedl_autonomous_multicloud_serverless_deployment_optimized_management)

[Watch the talk on YouTube](https://youtu.be/07xrPFjb3Go).

## Watch the talk

[Autonomous Multi-Cloud Serverless Deployment and Optimized Management](https://www.conf42.com/DevOps_2023_Maciej_Riedl_autonomous_multicloud_serverless_deployment_optimized_management) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
