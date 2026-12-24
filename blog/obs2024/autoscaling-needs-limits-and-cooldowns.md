# Autoscaling halves the bill only with a ceiling and a cooldown

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/autoscaling-needs-limits-and-cooldowns

In short: Preetham Vemasani (Uber) at Conf42 Observability 2024 on predictive vs reactive autoscaling, the thresholds that keep it cheap, and where research goes next

Autoscaling's pitch is that you pay for capacity only when traffic needs it. At Conf42 Observability 2024, Preetham Vemasani, Senior Software Engineer at Uber, walks through the two families of dynamic resource allocation, predictive and reactive, an AWS Auto Scaling example where halving the instance count halved the bill, and the configuration rules (upper bounds, cooldowns, monitoring) that decide whether autoscaling saves money or quietly multiplies it.

Set expectations: this is a short, high-level overview rather than an engineering teardown. The abstract mentions success stories from AWS, Netflix and Airbnb; in the talk they get a few sentences each. It works best as a first map of the topic.

## Predictive or reactive?

Preetham frames dynamic resource allocation through an e-commerce shop. It needs moderate capacity during business hours, peak capacity during a flash sale, and very little when the store is closed. Allocate by need and you get both better service and a smaller bill.

Most techniques fall into two buckets. Predictive scaling forecasts load from historical data and provisions ahead of time: you know the sale is coming, so the capacity is there before the customers arrive. Netflix is his main example, scheduling capacity on AWS from the viewing patterns in its user data. Reactive scaling responds to what is happening now: a sudden rush arrives, the system adds resources instead of falling over. AWS, Google Cloud and Azure all offer both. He calls predictive scaling the more cost-efficient of the two, provided it is watched closely.

## Does it actually save money?

The AWS Auto Scaling example is simple arithmetic: instance count went from 10 to 5, daily cost from $9.98 to $4.99 and monthly cost from $299.52 to $149.76, a 50% reduction on both. It's a toy-sized case, but it shows the mechanism.

## How do you keep autoscaling from running away?

This is the most useful part. Three rules:

- **Observability first.** Predictive scaling in particular needs solid monitoring and alerting, because when the forecast is wrong you want to know before your users do.
- **Upper and lower bounds.** Without a ceiling, a scaling policy can keep adding resources and the bill grows with it. Set the maximum from what the business is willing to pay, not from what the cloud will give you.
- **Cooldown periods.** After a spike, don't scale straight back down. A cooldown avoids flapping and protects transactions that are still in flight.

The theme is balance: optimise for performance, but with a budget you have agreed on in advance. And capacity isn't automatically useful. As Preetham said at Conf42 Observability 2024, "adding more resources doesn't automatically work for most of the services": each application has to be able to consume what it is given, and each team needs to evaluate how scaling actually affects its service.

## Where is it heading?

He sees machine learning as the next step for predictive scaling, with models trained on years of usage data producing near-perfect schedules, and reinforcement learning as a promising way to tune scaling policies continuously. Serverless makes autoscaling even more central: when no service is tied to a particular server, the platform has to place and replicate work on demand. IoT and edge computing push the same ideas toward real-time, time-sensitive workloads.

His pick for the biggest research opportunity is multi-cloud and hybrid cloud. If one microservice runs on AWS, another on Google Cloud and the database on Azure, scaling one side without the others invites rate limiting and degraded performance. Cross-cloud autoscaling, multi-objective optimisation, security, data privacy and regulatory compliance round out his list of open problems, along with a call for closer collaboration between industry and academia.

## Who should watch

Engineers and managers new to autoscaling who want the vocabulary and the guardrails in one sitting. If you already tune Kubernetes autoscalers for a living, pick one of the deeper talks below.

## Related Conf42 talks

- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.
- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling).
- Joshua Fox on [Kubernetes autoscaling and reliability](https://www.conf42.com/Observability_2026_Joshua_Fox_kubernetes_autoscaling_reliability) at Conf42 Observability 2026.

[Watch Preetham Vemasani's talk](https://www.conf42.com/Observability_2024_Preetham_Vemasani_dynamic_resource_allocation)

[Watch the talk on YouTube](https://youtu.be/j_jpvkSjzhg).

## Watch the talk

[Dynamic Resource Allocation and Cost Efficiency in Cloud Computing: Empirical Insights and Future Directions](https://www.conf42.com/Observability_2024_Preetham_Vemasani_dynamic_resource_allocation) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
