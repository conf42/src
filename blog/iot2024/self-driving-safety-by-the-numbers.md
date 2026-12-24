# Self-driving safety by the numbers, from 1,500 ms humans to 300 ms cars

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/self-driving-safety-by-the-numbers

In short: Rajesh Kamisetty (S&P Global) at Conf42 Internet of Things (IoT) 2024 on how sensor fusion and neural networks make autonomous vehicles safer

A human driver needs about 1,500 milliseconds to react; an autonomous vehicle, by the figures Rajesh Kamisetty quotes, needs about 300. At Conf42 Internet of Things (IoT) 2024, the Lead Software Engineer at S&P Global gave a guided tour of how self-driving cars see, decide and fail safely, and why he thinks reaction time is the whole safety argument in one number.

Kamisetty comes at the topic as a data engineer with 14 years in the field, not as someone who builds cars, and the talk is pitched accordingly: an overview of the stack and the metrics that matter, for people who want to know how the pieces fit together.

## What does an autonomous vehicle actually sense?

The talk starts with the perception hardware and the numbers attached to each piece. Sensor fusion is the umbrella: sensors placed around the vehicle build a 360-degree picture that the software maps and acts on. Under it sit three families of sensors:

- **LiDAR** (Light Detection and Ranging) emits laser light to measure distance and depth, does 128-layer scanning across 360 degrees and reaches about 250 metres.
- **Cameras** capture more than 120 frames per second, with infrared for low light, and feed neural networks that interpret the images.
- **Radar** detects vehicles at around 300 metres, with accuracy he puts at plus or minus 0.1 metre.

He also cites the data rate: about 1.5 terabytes of sensor data per hour, processed alongside other inputs by the on-board models.

## Tesla bets on cameras, Waymo on everything

The most useful comparison in the talk is the split between the two best-known approaches. Tesla's Full Self-Driving is vision-only: better pictures, more of them, processed faster. Kamisetty points to two reasons for that bet. Tesla's large fleet gives it a much bigger data set than its rivals, and cameras are cheaper than LiDAR.

Waymo combines LiDAR, radar and cameras into one perception system, builds a high-definition map and pinpoints the vehicle's position within it. More hardware on the roof, more redundancy in what the car knows about its surroundings.

## Pedestrians are harder than cars

The neural networks behind these vehicles, he says, process almost 250,000 scenarios per iteration. Vehicle detection sits at 98% accuracy and pedestrian detection at 95%. The gap has a plain explanation: pedestrians step off the kerb without signalling.

"pedestrians are moving objects like moving people. So they come, they may suddenly cross the street or they suddenly pop in between," Rajesh Kamisetty said at Conf42 Internet of Things (IoT) 2024.

Reaction time is where the safety case lives. He cites a 37% reduction in collisions compared with human drivers, while being careful to call it a statistic rather than proof that autonomous vehicles are better. Mean time between failures is quoted at 50,000 hours.

## Where the numbers need to go next

The forward-looking part of the talk sets targets. Neural processing units are approaching 1,000 TOPS (tera operations per second). Communication latency between sensors and the rest of the system is heading for 5 milliseconds or less. Reaction latency, today around 300 milliseconds, is being pushed towards 100. Reliability needs to sit at 99.99% or better, because, as he puts it, you cannot get stuck in the middle of the road.

On the regulatory side he names ISO 26262 for functional safety and SOTIF (safety of the intended functionality), plus the validation regime: real-world miles driven, simulation runs, and edge cases such as snow, fog, rain and hail. He deliberately sets aside the ethics questions (who the car protects in an unavoidable collision) to stay on the technology.

## Who should watch

Engineers outside the automotive world who want a quick map of the autonomous vehicle stack: which sensors do what, how Tesla and Waymo differ, and which metrics the industry tracks. If you already work on perception systems, this is a primer, not new material, and the figures are industry-level claims, not results from a system the speaker built.

## Related Conf42 talks

- Utham Kumar on [V2X communication for vehicles](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles) at Conf42 Golang 2025.
- Rajesh Reddy on [an introduction to ADAS and autonomous driving](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles) at Conf42 DevOps 2024.
- Maksim Lykov on [IT in the automotive business](https://www.conf42.com/Internet_of_Things_IoT_2024_Maksim_Lykov_it_automotive_business), also at Conf42 Internet of Things (IoT) 2024.

[Watch Rajesh Kamisetty's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Rajesh_Kamisetty_ai_safety_autonomous)

[Watch the talk on YouTube](https://youtu.be/csyROTRzReQ).

## Watch the talk

[AI-Driven Safety Innovations: Advancing Autonomous Vehicle Technology Through Real-Time Intelligence](https://www.conf42.com/Internet_of_Things_IoT_2024_Rajesh_Kamisetty_ai_safety_autonomous) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
