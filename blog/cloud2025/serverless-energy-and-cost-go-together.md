# In serverless, the energy bill and the cloud bill move together

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/serverless-energy-and-cost-go-together

In short: UBS associate director Neetu Gangwani at Conf42 Cloud Native 2025 on energy-aware autoscaling, ARM hardware and carbon-aware pricing for serverless.

Serverless made idle servers someone else's problem; it didn't make their electricity disappear. At Conf42 Cloud Native 2025, Neetu Gangwani, Associate Director at UBS, argued that energy efficiency and cost efficiency in serverless computing are the same optimisation seen from two sides, and surveyed the strategies, case studies and open problems where they meet.

Scope note: this is a survey talk built on industry figures and anonymised case studies rather than one system Neetu ran. Read the numbers as reported claims and the structure as the takeaway.

## Why serverless won, and what it hides

Neetu starts with the familiar case for serverless: platforms that scale from a few requests to millions within milliseconds, pay-per-use pricing down to the millisecond, and operations simple enough that developers deploy faster because nobody patches servers. The catch is that as serverless workloads grow, so does their energy footprint, and data centres already use a meaningful share of the world's electricity. Fine-grained billing makes cost visible; energy stays invisible unless you go looking.

## Three levers on the energy footprint

She groups the techniques into three:

- **Energy-aware autoscaling**: ML models that learn from historical workload patterns and real-time metrics to allocate resources, aiming to cut waste without hurting response times.
- **Hardware-software co-design**: ARM-based processors and specialised accelerators that do the same work on less power than traditional x86, plus firmware tuning.
- **Function chaining optimisation**: co-locating functions and caching data so chained functions stop shipping the same payloads back and forth, and removing redundant compute cycles.

The third one is the most actionable for application teams today. A chain of functions that each re-fetch and re-serialise the same data is paying twice, once in invocations and once in watts.

## Pricing that knows about carbon

The more speculative part is carbon-aware pricing: models that factor real-time energy cost and environmental impact into the price, nudging workloads toward times and regions where energy is cleaner or cheaper. Paired with AI-driven allocation and energy monitoring, Neetu presents it as a way to cut both power use and spend. It's an emerging idea rather than something every provider offers, so treat it as a direction to watch.

## Case studies and the hard parts

She describes three anonymised examples: a Fortune 500 retailer running Black Friday on serverless with lower server energy use, a national healthcare network processing real-time patient data, and a global investment firm moving its trading platform to serverless. Each comes with energy and cost reductions, but without names or methodology.

The challenges are where the talk is most useful. There are no standard energy benchmarks, so comparing providers is hard. Per-tenant energy attribution in shared environments is still unsolved, which matters because serverless is multi-tenant by design. And regulation is arriving, with the EU Green Deal and regional carbon reporting among the frameworks she mentions. Her future directions call for industry collaboration on green computing standards and for giving developers energy monitoring tools and practical guidelines, because you can't optimise what you can't see.

## Who should watch

Architects and FinOps practitioners who need to add a sustainability dimension to cloud decisions, and teams facing carbon reporting requirements. If you want a hands-on Lambda tuning session, look elsewhere; this is the strategic map.

## Related Conf42 talks

- [Neel Shah on green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software), the broader practice beyond serverless.
- [Yan Cui on serverless cost-saving tips](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips), concrete moves on the cost side of the same equation.
- [Clifton Reddy on green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable), efficiency at the level of the code itself.

[Watch Neetu Gangwani's talk](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless)

[Watch the talk on YouTube](https://youtu.be/zQcu1zP2wdM).

## Watch the talk

[Energy-Efficient and Cost-Optimized Serverless Computing: Strategies, Challenges, and Future Directions](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
