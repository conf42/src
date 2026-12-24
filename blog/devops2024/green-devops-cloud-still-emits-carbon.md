# Your cloud still burns carbon, it just burns it somewhere else

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/green-devops-cloud-still-emits-carbon

In short: Neel Shah (Internauts Infotech) at Conf42 DevOps 2024 on green DevOps - measuring cloud carbon and cutting it with right-sizing and carbon-aware scheduling

Moving to the cloud does not make your carbon footprint disappear; it moves it into someone else's data centre. At Conf42 DevOps 2024, Neel Shah, Product Manager at Internauts Infotech and an organiser of local Google Cloud, Docker, CNCF and HashiCorp communities, gives a short introduction to green DevOps: how emissions from software are counted, which tools measure them, and a checklist of changes that cut carbon and the cloud bill at the same time.

It is a first talk on the topic, compact and checklist-shaped, and a good one to hand to a team that has never looked at the emissions side of its infrastructure.

## Is hosting on the cloud carbon-free?

He opens with the misconception and answers it straight away: "I have all my data on cloud so I don't emit carbon dioxide. Is that true? No." Every site and application hosted in a data centre emits indirectly, because the data centre does. Green DevOps, as he defines it, puts environmental impact up front alongside speed and functionality, and the pitch is that it pays twice: less energy means less CO2 and lower cost.

## How is software carbon counted?

Shah walks through the Greenhouse Gas Protocol's three scopes. Scope 1 is fuel you burn directly. Scope 2 is indirect emissions from the electricity you buy. Scope 3 is everything else, from business travel to purchased materials. For DevOps teams, he explains, hosting in a private cloud lands in scope 2, while hosting on public or hybrid cloud lands in scope 3.

To compare workloads and regions he points to the Green Software Foundation's carbon intensity formula, which accounts for the energy consumed and the emissions embodied in the hardware. For measurement, the big three each have their own tooling: the AWS carbon footprint tool, Google Cloud Carbon Footprint and Microsoft's sustainability calculator for Azure, and Google's console flags low-CO2 regions when you pick one. The open source option he recommends is Cloud Carbon Footprint, which takes your cloud billing data and turns it into an emissions dashboard.

## What actually cuts emissions?

The practical list is the part to screenshot:

- Cache static data so repeat visits do not recompute or refetch it.
- Delete unused storage and keep infrastructure at the bare minimum.
- Prefer stateless designs and queue non-urgent requests instead of processing everything at once.
- Scale down when not in use, and use serverless services that scale to zero.
- Right-size instances, use spot instances where they fit, and cap autoscaling groups and containers.
- Choose regions or zones the cloud provider marks as lower carbon.

None of it needs a big programme, and he suggests rolling it in gradually.

## Carbon-aware computing in three moves

The more interesting section covers carbon awareness. Temporal shifting means scheduling non-urgent work for when the grid's carbon intensity is low. Demand shaping means degrading gracefully when it is high: serve lower-resolution images or video, or run a Jenkins-style CI farm on fewer worker nodes and queue the rest instead of running everything in parallel. Spatial shifting means routing requests to the region with the lower carbon intensity rather than simply the nearest one, which he describes Google doing on top of its load balancing.

His closing example ties it to FinOps: a service running five nodes by day, when solar power keeps carbon intensity low, can drop to two or three at night. Same scale-down, two wins.

## Who should watch

Engineers and managers new to sustainable software who want the vocabulary and the tool names in one sitting. Teams already reporting scope 3 emissions will not find new methods here.

## Related Conf42 talks

- Katarzyna Wojdalska on [the carbon footprint of websites](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites) at Conf42 JavaScript 2022.
- Julia Ziebinska on [reducing the web's carbon emissions](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions) at Conf42 JavaScript 2023.
- Pini Reznik on [moving from error budgets to carbon budgets](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pini_Reznik_error_carbon_empowering) at Conf42 SRE 2024.

[Watch Neel Shah's talk](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software)

[Watch the talk on YouTube](https://youtu.be/I5hhTJoNHbk).

## Watch the talk

[Green DevOps: Building Sustainable Software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
