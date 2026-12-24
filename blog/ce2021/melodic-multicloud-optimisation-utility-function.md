# Let a solver pick your cloud, then let it change its mind

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/melodic-multicloud-optimisation-utility-function

In short: Paweł Skrzypek and Alicja Reniewicz (7bulls.com) at Conf42 Chaos Engineering 2021 on Melodic, open-source multi-cloud deployment that re-optimises itself

Minimise cost and the optimal deployment is no deployment at all; maximise performance and you rent the biggest machines going. Paweł Skrzypek, CTO of 7bulls.com, and Alicja Reniewicz, full stack engineer there, showed at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Pawe_Skrzypek_Alicja_Reniewicz_proactive_optimization_cloud_resources) how Melodic turns that trade-off into a utility function and a solver, then keeps re-solving it as metrics come in.

Melodic is an open-source platform, built in the EU Horizon 2020 Melodic project and developed further by 7bulls.com, released under the Mozilla Public License 2.0. It deploys virtual machines, containers, serverless functions and big data frameworks across cloud providers, and chooses the resources for you.

Honest scope: the abstract leads with forecasting-based proactive optimisation. In the talk, Melodic reacts to current metrics, and forecasting is presented as the next step in its successor project, Morphemic.

## How does Melodic decide what to deploy?

You model the application once in CAMEL, a cloud-agnostic modelling language Skrzypek compares to TOSCA with extras: components, connections, security, infrastructure, plus requirements, constraints and a utility function. Melodic turns that model into a constraint programming problem, fetches offers from the providers with prices and hardware specs, and solves for the deployment with the highest utility.

The utility function can mix technical metrics (CPU, memory) with business ones such as average response time or time to process a job. When a metric crosses its threshold, which Melodic calls an SLO violation, it starts a new optimisation with the fresh values and reconfigures the running application. The solvers include constraint programming, genetic algorithms and Monte Carlo tree search with a neural network, in the spirit of AlphaGo.

Under the hood: one microservice per module, Mule ESB community edition as the control plane, Camunda for the BPM flow, ActiveMQ for metrics.

## What did it save in practice?

The first case is AI Investments, a Polish fintech that trains a separate forecasting model for each of more than 200 markets and retrains them regularly. Training starts on premises; if Melodic estimates it will take too long, it adds cloud workers, re-estimates, adds more if needed, and removes every cloud resource when the job finishes.

The headline figure is $175,000 over three years, measured as the gap between optimal and non-optimal deployments. "Probably the real savings are lower but are still very significant," Skrzypek said at Conf42 Chaos Engineering 2021, which is the kind of footnote vendor talks usually leave out. The methodology is published on the Melodic site.

The second case is a Spark application that finds mutations in genomes against a reference genome, used by researchers at a Polish university who want each job done within an hour.

## What does the demo show?

Reniewicz deploys that genome application on AWS from a Melodic instance. She uploads the CAMEL model, keeps the AWS credentials in a secure store behind placeholders rather than in the model, and walks through the process view: fetching offers, generating the constraint problem (one to ten Spark workers, core counts, provider), reasoning, deploying. There is also a simulation mode that shows the chosen solution without starting real machines.

A Grafana dashboard shows a traffic light for whether the job will finish in its 60 minutes. With one worker the light goes red, the estimate says at least four to seven cores are needed, and Melodic triggers a reconfiguration that adds a second worker, which appears in the Spark master UI moments later. Near the end of a run it removes workers it no longer needs.

## What comes next?

Morphemic adds two ideas. Polymorphic adaptation changes the architecture itself, for example swapping VMs for serverless or moving work to GPUs and FPGAs. Proactive adaptation forecasts the workload and reconfigures ahead of the spike, closing the window in which a reactive system is still catching up.

## Who should watch

Teams with batch or ML training jobs that have deadlines and budgets, and anyone curious about treating deployment as an optimisation problem. It's a project presentation with a live demo, light on chaos engineering despite the event.

## Related Conf42 talks

- Paweł Skrzypek and Alicja Reniewicz on [autonomous multi-cloud serverless deployment](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment) at Conf42 Cloud Native 2021.
- Lawrence Finn on [breaking the cloud with a multi-cloud sidecar](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar).
- Adrienne Tacke on [multi-cloud magic clusters](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters).

[Watch Paweł Skrzypek and Alicja Reniewicz's talk](https://www.conf42.com/Chaos_Engineering_2021_Pawe_Skrzypek_Alicja_Reniewicz_proactive_optimization_cloud_resources)

[Watch the talk on YouTube](https://youtu.be/LrPYtefkHJ4).

## Watch the talk

[Forecasting based proactive optimization of cloud resources](https://www.conf42.com/Chaos_Engineering_2021_Pawe_Skrzypek_Alicja_Reniewicz_proactive_optimization_cloud_resources) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
