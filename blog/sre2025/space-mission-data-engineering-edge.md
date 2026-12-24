# Space missions run on data pipelines as much as on rockets

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/space-mission-data-engineering-edge

In short: Siddhartha Parimi of Dell Technologies at Conf42 SRE 2025 on the data engineering behind space missions, from onboard filtering to James Webb pipelines.

If rocket science is the body of a space mission, data engineering is the brain and nervous system. That is the framing Siddhartha Parimi, a product manager at Dell Technologies, used at Conf42 Site Reliability Engineering (SRE) 2025 to walk through how missions collect, compress, filter and process the data they send home, and why so much of that work now happens on the spacecraft itself.

It is a light, accessible talk with plenty of analogies, closer to an engaging introduction than an engineering deep end. That makes it a good one to share with people outside the data team.

## The volumes are real

Siddhartha opens with scale. A single mission can send back hundreds of gigabytes a day, and he says the International Space Station alone generates nearly a terabyte daily. Storing that is the easy part. The hard part is collecting it efficiently over thin, distant links, processing it in near real time, and making it usable for scientists around the world.

His comparison for life without modern techniques: streaming Netflix over a dial-up connection. Anyone who has tried to pull logs from a remote site over a bad VPN will feel that one.

## Distributed systems and smart compression

The ground side runs on distributed architectures: instead of one big computer, many smaller nodes process in parallel, which lets agencies scale on demand and serve many simultaneous data requests from several missions. He likens it to a kitchen of chefs each preparing part of the meal.

Compression is treated as triage, not just shrinking. Data goes through initial cleanup, priority tagging, analysis and long-term storage, optimised for both speed and scientific value. He cites compression ratios as high as ten to one, which on a deep-space link is the difference between getting the picture today or next week.

## Decide on board, send only what matters

The most transferable section is edge processing. Spacecraft now filter and compress data on board, prioritise what matters most, make some mission adjustments autonomously, and transmit only the important parts. Siddhartha compares it to phone face recognition working without internet, and says this runs at under five watts per node.

The reason is latency. With round trips to Mars measured in many minutes, a spacecraft cannot wait for Earth to tell it how to respond to a solar flare or a fault. He describes onboard real-time processing with latency under 10 milliseconds: sensors capture, processing evaluates, the spacecraft acts, and only critical events are relayed home.

The compute picture has three tiers: small radiation-hardened processors in orbit, big supercomputers on the ground for heavy analysis, and cloud platforms in between coordinating the two.

## James Webb as the case study

The James Webb Space Telescope is the worked example. Siddhartha says it sends back around 40 GB of data a day, which goes through onboard filtering and then layered processing pipelines on Earth that turn raw light signals into images and discoveries. He ties the topic back to the economy too, citing satellite communications as the largest slice of a $423.8 billion space economy, from GPS and weather to agriculture and finance.

The look ahead includes AI-driven autonomous spacecraft, a delay-tolerant interplanetary internet, quantum computing for mission planning and encryption (which he labels early days), and orbital cloud computing where spacecraft share compute and storage. Literally a cloud in space.

## Who should watch

Data and platform engineers who enjoy a good analogy, anyone working on edge or bandwidth-constrained systems, and people curious about how space missions handle data. If you want detailed pipeline code or specific mission software, this overview stays above that level.

## Related Conf42 talks

- [Microservices above the Cloud: Designing the International Space Station for Reliability](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Barron_MicroservicesCloud_International_Space_Station_for_R) by Robert Barron reads the ISS as a reliability case study.
- [Harnessing Data from the Cosmos](https://www.conf42.com/Golang_2025_Siddhartha_Parimi_space_data_exploration) is Siddhartha Parimi's companion talk on the same theme at Conf42 Golang 2025.
- [Bringing AI to the Edge: How ML is Powering the Future of IoT](https://www.conf42.com/Machine_Learning_2025_Gayathri_Jegan_Mohan_iot_edge_future) by Gayathri Jegan Mohan covers onboard intelligence closer to Earth.

[Watch Siddhartha Parimi's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Siddhartha_Parimi_unlocking_cosmos_revolutionizing)

[Watch the talk on YouTube](https://youtu.be/Xnr0ut5v9Sk).

## Watch the talk

[Unlocking the Cosmos: Revolutionizing Data Engineering for Space Exploration](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Siddhartha_Parimi_unlocking_cosmos_revolutionizing) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
