# Monitor what your ML pipeline ships, not just what it burns

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/monitor-ml-output-like-a-product

In short: Hila Fox (Augury) at Conf42 Machine Learning 2021 on monitoring the detection lifecycle of an AI engine with Grafana alerts and deploy tags

CPU graphs will not tell you that a detector quietly stopped finding broken pumps. At Conf42 Machine Learning 2021, Hila Fox, Squad Leader and backend developer at Augury, explains how her squad monitors the output of the company's AI pipelines as a product: count what the models emit, track each detection through its lifecycle, and alert when the statistical shape of that flow changes.

It is a practitioner talk from a team that owns the layer between the AI engine and the customer-facing apps, and it lands on a pattern any ML team with downstream consumers can copy.

## What does the AI engine do?

Augury sells machine health for manufacturing: its own IoT sensors (vibration, temperature and magnetic field) on motors and pumps, a node that collects their data over Bluetooth and sends it to the cloud, an AI engine that diagnoses it, and a line of human vibration analysts on top. The customers are large manufacturers, including Pfizer and Heineken, which as Fox puts it keep the beer and the toilet paper coming.

The numbers explain why monitoring matters. Augury has more than 50 million hours of machine monitoring and over 80,000 machines diagnosed. Each machine produces about 1.3 million points per hour, reduced to roughly 1,000 features per hour by a feature extraction model. Dozens of algorithms sit on top: semi-supervised anomaly detectors that learn a baseline per machine and aim for high recall, and fault detectors matching the signatures of specific faults such as bearing wear. Three algorithm squads, three product squads and a data engineering team all touch the flow.

## Why is the detection management layer the risky bit?

Every hour, every detector outputs detections with a confidence. They all land in the detection management layer, which decides what reaches customers and analysts. "So we can even call this maybe a single point of failure," Hila Fox said at Conf42 Machine Learning 2021. It consumes from many producers, publishes to many consumers, and contains logic of its own.

That logic filters hard: 99.87% of detections never get past it, which is the point, since customers should only see what they need to act on. It also means a silent failure upstream looks exactly like a quiet week.

Fox splits risk into expected changes, such as new features, which you can de-risk with staging, dry runs in production and feature switches, and unexpected ones. Those include bad deployments where a detector simply stops emitting, interface changes between squads, and configuration changes. Her real example: a DevOps security change stopped two detectors from generating detections. The new monitoring caught it, the change was reverted, and it was reapplied properly.

## Black box, white box, or both?

Citing the Google SRE book's split between white-box monitoring (internal metrics like CPU and memory) and black-box monitoring (externally visible behaviour), Fox argues the detection management layer is both. It is a consumer of the AI engine, which makes it look like black-box monitoring, and it applies product logic that decides what users see, which makes it look like white-box monitoring.

So the team monitors that internal product process. They found patterns they could commit to statistically across the machine pool, not per machine: how many detections arrive per detector, how many are filtered by low confidence, how many are filtered by machine state (a machine already alerted on does not need a second alert), and how many are propagated. Those lifecycle states became metrics in Graphite, visualised in Grafana.

## Getting proactive with alerts

The first alerts covered one detector, bearing wear, with four rules: not too many and not too few detections arriving, a limit on filtered detections, and bounds on propagated ones. They went to a Slack channel called detections monitoring. Absolute thresholds made it noisy at first, and the team was considering a switch to percentage change. Once it calmed down, Fox ran a workshop with the algorithm team and they added dashboards and alerts for every detector.

The trick worth stealing is Grafana annotations. Every service posts a deployment tag on release with the Git hash, the person who deployed and the service name, drawn on the graphs. When detections drop off a cliff, the culprit is a vertical line away, and the fix starts with a direct message instead of an investigation.

Her conclusions: keep customers at the centre, internal teams included, aim for fast response rather than a zero-bug product, and make it easy for teams to talk to each other. The org grew from eight people on the diagnosis flow to seven squads, which is when this stops being optional.

## Who should watch

Teams whose models feed other teams or customers, and SREs asked to put an ML system on call. Expect architecture and practice, not code.

## Related Conf42 talks

- [Marianna Diachuk on deploying ML models and all the things that go wrong](https://www.conf42.com/Machine_Learning_2021_Marianna_Diachuk_Deploying_machine_learning_models), also at Conf42 Machine Learning 2021.
- [Nidal Albeiruti on feature engineering for binary IoT sensors](https://www.conf42.com/Machine_Learning_2021_Nidal_Albeiruti_Feature_Engineering_Techniques_Binary_IoT_Sensors), more IoT data meeting ML.
- [Karl Weinmeister on ten things that go wrong with ML projects](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects), including drift and continuous evaluation.

[Watch Hila Fox's talk](https://www.conf42.com/Machine_Learning_2021_Hila_Fox_Monitoring_AI_Pipelines_Output_As_Product)

[Watch the talk on YouTube](https://youtu.be/NWjh8MY51o8).

## Watch the talk

[Monitoring AI Pipelines Output As Product](https://www.conf42.com/Machine_Learning_2021_Hila_Fox_Monitoring_AI_Pipelines_Output_As_Product) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
