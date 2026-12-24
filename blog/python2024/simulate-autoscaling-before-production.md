# Tune your AWS autoscaling in a notebook, not in production

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/simulate-autoscaling-before-production

In short: Gustavo Amigo (Amazon Prime Video) at Conf42 Python 2024 on simulating AWS autoscaling with pandas to pick scaling parameters that hold up in production

The usual way to fix autoscaling that is too slow is to bump the scale-up increment, watch the next traffic spike, and hope. At Conf42 Python 2024, Gustavo Amigo, Senior Software Development Engineer at Amazon Prime Video, does it the other way round: load test one host, fit a line, write a small autoscaling simulator in Python, brute-force the parameters, and only then touch production. The parameters it picked worked on the first real load test.

The machine learning in the title is a linear regression, and that is the point: ordinary data science tooling (pandas, Jupyter, Locust, boto3) goes a long way on infrastructure problems.

## What is the problem?

A service on AWS Elastic Beanstalk behind an Application Load Balancer, running on t3.micro EC2 instances in an autoscaling group, with very standard settings: add or remove one host at a time, scale up when average CPU is above 25%, down below 15%, the threshold has to be breached for five minutes, and a new host takes three to four minutes to come up.

The traffic shape is the nasty one: ramp to 30,000 requests per minute over ten minutes, then surge to close to 150,000 within eight minutes. Gustavo notes this happens in real life, with Black Friday, promotions, or a marketing email nobody told the team about. Too conservative and you pay for idle hosts; too aggressive, or rather too slow, and the service falls over.

## How do you find one host's limits?

Load test a single host with Locust, then pull the CloudWatch metrics into pandas with boto3. A practical tip: save them to CSV straight away, because CloudWatch drops high-resolution data after a while (he cites around 24 hours for 10-second granularity).

Two findings come out of the notebook. CPU against requests per minute is linear, which he checks rather than assumes, and the regression gives about 35% CPU at 40k RPM for one host. And latency is fine until CPU passes 50%, then it falls apart. That 50% becomes the hard limit: keep every host below it, while using as much CPU as possible so the fleet is not paying for idle capacity.

## Why simulate instead of testing in production?

Changing scaling parameters in production is risky and slow: you change something, often overnight, wait, then run a load test that must not cause the outage you are trying to prevent. So he writes a simulator that models the AWS policy (five minutes over threshold, trigger a scale-up, wait three to four minutes for a healthy host, spread the load) and a traffic shape generator producing the surge as a dataframe.

With the default settings, the simulated CPU stays well above 50% for around 15 minutes, because the surge arrives while the fleet is still one or two hosts. The first instinct, scale up two hosts at a time instead of one, does not fix it either. That is exactly what teams do in production, he says, and some give up on dynamic scaling and just run ten hosts all the time.

## What did the search find?

Two loops: scale-up increments from 1 to 10 and upper thresholds from 11% to 35%. Keep only runs whose maximum CPU stays under 50%, then rank by average CPU utilisation. The winner: scale up two hosts at a time at a 15% upper threshold, with a predicted average CPU of about 16% and a peak of 39%.

Then production. A 40-minute Locust run with a ramping user count peaked at around 120k RPM rather than the planned 150k, but hosts were added two at a time, CPU peaked at roughly 26 to 27%, and response times stayed stable. "I ran the load testing in production, and it just worked," Gustavo Amigo said at Conf42 Python 2024. Comparing the two runs also improved the model: real AWS started adding hosts earlier than the simulator but added them more slowly.

## Who should watch?

SREs and DevOps engineers who own an autoscaling group and have never quite trusted its numbers. The technique, he argues, carries over to capacity planning, alarms, caching and troubleshooting, because observability tools alone hit their limits fast. The abstract mentions alarms and caches; the talk only works through autoscaling, but the method is the takeaway. The code is in his conf42-python-24 repository on GitHub.

## Related Conf42 talks

- Chris Nesbitt-Smith on [proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.
- Rob Richardson on [horizontal autoscaling](https://www.conf42.com/Kube_Native_2022_Rob_Richardson_horizontal_autoscaling) at Conf42 Kube Native 2022.
- Adelina Simion and Andy Kuszyk on [load testing F1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) at Conf42 Golang 2022.

[Watch Gustavo Amigo's talk](https://www.conf42.com/Python_2024_Gustavo_Amigo_cloud_infrastructure_optimization)

[Watch the talk on YouTube](https://youtu.be/bUYA2c3LvJk).

## Watch the talk

[Empowering AWS DevOps with Python and Machine Learning: Real-Life Applications for Cloud Infrastructure Optimization](https://www.conf42.com/Python_2024_Gustavo_Amigo_cloud_infrastructure_optimization) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
