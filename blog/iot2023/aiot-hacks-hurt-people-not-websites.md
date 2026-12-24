# When AI meets IoT, a hack stops being a website outage

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/aiot-hacks-hurt-people-not-websites

In short: Susie Su (Signify (Philips Lighting)) at Conf42 IoT 2023 on why AIoT puts security first, because hacked devices act on the physical world

A compromised web app costs you uptime and money. A compromised device that controls heat, motion or a gas pipeline can cost lives. That asymmetry is the core of Susie Su's talk at Conf42 IoT 2023: Su, Global Software Operations Architect at Signify (Philips Lighting), maps where AI and IoT meet (AIoT) and argues that security has to come first, for the AI models and the devices alike.

It is a short, high-level overview, closer to a map of the territory than a how-to. The abstract also promises job-market impact; the talk itself sticks to use cases and security.

## What AIoT looks like in practice

Su defines AIoT simply as AI plus IoT and gives three arenas: automated vehicles (Tesla, Waymo, Mobileye, Cruise, Baidu), smart cities (lighting, which is Signify's business, plus video surveillance, traffic monitoring and smart buildings), and manufacturing, where deep neural networks do product quality checks on the production line.

She then picks five AI subfields and pins each to a real product:

- **Natural language processing**: smart speakers with Alexa, Google Assistant or Siri, using voice recognition so people can talk to a device.
- **Expert systems**: IBM Watson in hospitals for medical diagnosis.
- **Machine vision**: quality inspection on production lines.
- **Planning**: self-driving cars choosing routes.
- **Robotics**: Boston Dynamics' Spot, navigating terrain and joining rescue missions in places too dangerous for people.

## Why does a hacked device matter more than a hacked server?

This is the sharpest point in the talk. Susie Su said at Conf42 IoT 2023: "If our traditional software, if it has been hacked by AI, it will just cause your website downtime or your financial losses." A device is different. Her example is a smart home pushed to heat a bedroom past 100 degrees Celsius: that doesn't lose data, it kills someone.

Industrial control systems (ICS) raise the stakes again. She points to a timeline of ICS security incidents, including a 2012 cyber intrusion campaign against gas pipelines, and to the nuclear industry: attacks on that kind of infrastructure could damage a city or a country, not a handful of users.

## Where IoT security sits

Su places IoT security inside the familiar taxonomy: information security contains cybersecurity, which spans network, cloud, endpoint, application and IoT security. Under IoT security she lists 5G networks, the Internet of Vehicles and industrial IoT, with ICS inside that. The old classifications still apply; AI just widens the scope fast.

AIoT security then has three parts to protect: the AI model, the physical device, and the connection and data flowing between them.

## The AI security checklist

For the model side, she runs through a list worth pinning next to any AIoT design review: data security, privacy preservation, information security, explainability and transparency (a black-box model trained with malicious intent could take a device somewhere nobody expects), IoT security itself, human-AI interaction security, model security as more and more models ship, bias and fairness, lifecycle security, regulatory compliance and hybrid AI-human security.

For the device side, the advice is the unglamorous one that most fleets still get wrong: firmware and hardware have bugs like any software, so IoT products need regular updates that patch vulnerabilities.

## Who should watch

Product managers, architects and students who want a quick overview of AIoT and a checklist for its security risks. Security engineers will find the taxonomy familiar and no technical depth; this is a starting point.

## Related Conf42 talks

- Susie Su on [the AI revolution in IoT and the workforce](https://www.conf42.com/DevSecOps_2023_Susie_Su_revolution_iot_workforce) at Conf42 DevSecOps 2023.
- Jonathan Williams on [IoT security threats](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.
- Brian Contos on [cameras, CACs and clocks in enterprise IoT](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot) at Conf42 Incident Management 2022.

[Watch Susie Su's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Susie_Su_ai_revolution_security_workforce)

[Watch the talk on YouTube](https://youtu.be/zZdlXYGQNew).

## Watch the talk

[Delving Deep into the Intersection of AI and IoT](https://www.conf42.com/Internet_of_Things_IoT_2023_Susie_Su_ai_revolution_security_workforce) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
