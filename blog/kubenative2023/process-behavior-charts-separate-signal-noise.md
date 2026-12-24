# Your 14-sale day was noise, and a process behavior chart can prove it

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/process-behavior-charts-separate-signal-noise

In short: Joel Tosi (Dojo & Co) at Conf42 Kube Native 2023 on moving from simple to impactful metrics, and using process behavior charts to tell signal from noise

A new release ships on day eleven, sales jump to 14, and everyone wants to celebrate. At Conf42 Kube Native 2023, Joel Tosi, co-founder of Dojo & Co, runs the numbers with a process behavior chart and shows that 14 sits comfortably inside the system's normal range. So does the 4 the next day. The release changed nothing. His talk is about getting past metrics that are easy to count, and about having the statistics to know when a change actually mattered.

It is a Kube Native talk with no Kubernetes in it, and that is fine: it is the talk to send your manager after someone asks for a cycle-time dashboard.

## Why measure at all?

Tosi admits he used to be the person who called every metric bad: cycle time alone, burndown charts, CPU percentages. Then he realised that is not a position. People want to know whether investments work, and as he put it, "When we can't measure what we should, we measure what we can. And then, of course, we optimize for the wrong thing."

He frames everything on a value stream from business hypothesis to customer. On the cheap left side, before code exists, exploit variability and try many ideas. Once you commit, minimise variability and deliver. And watch for suboptimising: making server deployment fast does not help if the rest of the stream is slow.

## Simple, directional, impactful

His three groupings work as a maturity ladder:

- **Simple**: easy to count, isolated. Number of defects, teams doing automated deployments, velocity. If you have nothing, start here.
- **Directional**: simple metrics over a time horizon. Is the defect rate falling? Did the infrastructure automation investment actually cut cycle time? Did better test automation reduce defects?
- **Impactful or economic**: these need intentionality. Cycle time for a delivery that mattered, systemic cost reductions, stopping bad ideas, shrinking queues and toil.

The catch with the top tier is agreement. Measuring a delivery that mattered requires the organisation to agree on what matters, what to do with bad ideas instead of falling for sunk costs, and why queues and toil are bad. He quotes Don Reinertsen's *Principles of Product Development Flow*: "When cycle times are long, innovation happens so late that it becomes imitation."

## How do you know a change made a difference?

With Walter Shewhart's charts, also called control charts or process behavior charts, which separate common-cause variation from special-cause variation. A stable system left alone keeps delivering within a range; the goal is not to react to noise.

The recipe from the talk: plot daily values and their average. Take the absolute difference between each consecutive pair of days, sum those, and divide by the number of differences (nine, in his ten-day example). Multiply by 2.67 and add and subtract that from the average to get the upper and lower limits. In his sales example the upper limit lands a little above 15 and the lower limit below zero, floored at zero. So anything from 0 to 15 is the system being itself, and day eleven's 14 earns no raises. Takeaways: be intentional about what you measure, get more frequent data points (weekly samples take a long time to say anything), and use it for product, process and tech changes alike.

## What he measures instead

The last third is where his attention had moved:

- **Predictability versus variability.** Organisations ask when things will be done but don't track how variable test setup, data, environments and dependencies are. Chain five steps that each work 80% of the time and the whole chain works about a third of the time. The fix is less variability, not more process. Variability also creates queues, and waiting is expensive.
- **Cognitive load.** Teams doing DevOps and DevSecOps juggle too many contexts, and it shows in big repos and bad coupling. Rearchitecting or replatforming is often the answer.
- **Information lead time.** How far up the org chart does a team go to get a decision? The fix is pushing context down to the people doing the work, which sounds easy and isn't.
- **Social learning and a diffusion index.** Team members self-assess skills; shrinking the gap between the highest and lowest self-assessed scores reduces reliance on single people and erodes silos.

His reading list: Mark Graban's *Measures of Success*, Donald Wheeler's *Understanding Variation* (where the multiplier is explained), and Reinertsen again.

## Who should watch

Engineering managers, platform leads and anyone who has been asked to prove a tooling investment paid off. The chart section alone will save you from at least one premature victory lap.

## Related Conf42 talks

- Steve Pereira on [flow engineering and value streams](https://www.conf42.com/DevSecOps_2022_Steve_Pereira_flow_engineering_boost_velocity_quality_happiness_value_stream) at Conf42 DevSecOps 2022.
- Marco Coulter on [avoiding Goodhart's Law with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels).
- Josh Armitage on [lean product development and SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Josh_Armitage_lean_product_development_SLOs).

[Watch Joel Tosi's talk](https://www.conf42.com/Kube_Native_2023_Joel_Tosi_metrics_matter_easy_impactful)

[Watch the talk on YouTube](https://youtu.be/C7O_P9p9pTw).

## Watch the talk

[Metrics that Matter - Moving from Easy to Impactful](https://www.conf42.com/Kube_Native_2023_Joel_Tosi_metrics_matter_easy_impactful) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
