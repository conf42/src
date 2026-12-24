# Half a million new factory robots a year, and almost none see a cloud

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/robots-rarely-see-a-cloud

In short: Chiara Civardi and Petr Aubrecht (Payara) at Conf42 Internet of Things (IoT) 2024 on putting a Jakarta EE edge server between robots and the cloud

Factories installed 541,302 industrial robots in 2023, and almost none of them send their data anywhere useful. At Conf42 Internet of Things (IoT) 2024, Chiara Civardi, Product Marketer at Payara Services, and Petr Aubrecht, Software Engineer at Payara Services, argue that the fix is an edge layer that filters robot data before the cloud ever sees it, and they show one built on Jakarta EE and the Payara Platform, with a live load test.

It is a vendor talk: the platform shown is Payara's own. The first half, on why robots and clouds don't mix, holds up whatever runtime you pick.

## What does the most common robot actually look like?

Not a humanoid, not a droid, not an Iron Man suit. Civardi opens by deflating the audience: the most common robot is a six-axis arm or a delta arm bolted to a factory floor. Her numbers come from the IFR World Robotics 2024 report: 162 robots per 10,000 employees, with automotive taking 25% of installations and electronics 23%. Cars need heavy parts assembled fast; chips need clean rooms that people contaminate.

Then the punchline. "All these 541, 000 robots rarely see a cloud," Chiara Civardi said at Conf42 Internet of Things (IoT) 2024. She means the digital kind, though the real kind is also scarce in a clean room.

## Why aren't robots sending data to the cloud already?

The payoff is obvious: condition monitoring from anywhere, maintenance scheduled into planned downtime, and predictive models trained on failure history across several plants, so you replace a worn part when it is worn rather than when the calendar says so.

The blockers are just as concrete. Shop floors produce too much data, too fast: industrial Ethernet runs at 100 Mbit/s to 1 Gbit/s, and if time-sensitive traffic doesn't arrive, the line stops. Pushing all of it to a cloud is slow and expensive. Plants keep their networks isolated for good reason, since an internet path to a robot controller is an invitation. And the equipment lives for about 25 years, so anything you add has to stay backward compatible for a very long time.

## Edge computing as the filter

The answer is processing at the periphery of the automation network, close to the robots. You don't want every message between a robot and its controller; you want the sensor readings that tell you about wear and tear. Civardi's split is neat: the cloud is where you develop the knowledge, the edge is where you put it into action. That keeps the cloud from becoming an expensive pile of raw telemetry, and keeps the shop floor reacting in time when the uplink has a bad day.

All of that edge logic has to run somewhere, which brings the talk to application servers. Her point: almost no plant builds its own robot, so it shouldn't build its own middleware either.

## Why Jakarta EE for a 25-year shop floor?

Aubrecht makes the case for a standards-based platform. Jakarta EE is a set of open specifications, each with an API, a Technology Compatibility Kit and several implementations, so servers from different vendors pass the same tests and you can switch vendors. He leans on backward compatibility: code written in 2008 still runs on current servers, give or take the javax-to-jakarta package rename, which tools handle. Payara delivers ARM images, so the same server runs on a small ARM box at the edge.

He also covers the knobs that matter on constrained hardware: thread pool size and thread type, including the virtual threads that arrived in Java 21. MicroProfile Metrics and Health come built in and expose Prometheus endpoints, so you get monitoring without writing code for it.

## The demo: 100 simulated robots against a stock server

The demo is the best part. A separate machine replays recorded robot data: time, arm position, temperature and voltage, about 3,500 measurements per cycle. An edge service stores each cycle and forwards it to a simulated data-mining cluster, with Prometheus and Grafana watching. Ten sources first, then 100, imitating a big factory sending as fast as it can. Aubrecht stresses that this is a stock server with no clever caching. He then kills the server so you can see the outage light up the dashboard.

The code is about as small as it gets: a REST endpoint that caches data, with counters added through MicroProfile Metrics annotations.

## Who should watch

Engineers working on industrial IoT who need to explain to an OT team why the cloud doesn't get the raw firehose, and Java developers wondering whether Jakarta EE belongs on edge hardware. Skip it if you want ML on the edge; the analytics side is simulated.

## Related Conf42 talks

- Youhana Hana on [building a smart robot with AWS IoT](https://www.conf42.com/Internet_of_Things_IoT_2023_Youhana_Hana_build_smart_robot_aws).
- Venukumar Chirlawar on [Rust in edge computing](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security).
- Akshat Kapoor on [real-time analytics in IIoT](https://www.conf42.com/Internet_of_Things_IoT_2024_Akshat_Kapoor_analytics_iiot), from the same event.

[Watch Chiara Civardi and Petr Aubrecht's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge)

[Watch the talk on YouTube](https://youtu.be/CAXEaXLutSc).

## Watch the talk

[At the Edge of Robotic Applications](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
