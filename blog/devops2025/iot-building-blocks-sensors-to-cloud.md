# Sensors, actuators, gateways, cloud: a quick tour of IoT's moving parts

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/iot-building-blocks-sensors-to-cloud

In short: Abdul Hameed Mohammed of 7-Eleven at Conf42 DevOps 2025 breaks IoT into four components and gives a four-step roadmap for adopting it.

Strip the buzzwords off IoT and you get four kinds of things: something that senses, something that acts, something in the middle that filters and secures, and somewhere the data ends up. At Conf42 DevOps 2025, Abdul Hameed Mohammed, Software Engineer at 7-Eleven with over nine years in IoT integration, cloud and full-stack work, used exactly that breakdown to explain how connected devices are changing healthcare, agriculture, manufacturing and homes, then finished with a short roadmap for businesses adopting it.

This is an introductory talk, fast and stat-heavy, and a decent first watch if IoT is new to you or your stakeholders.

## The scale argument

Abdul opens with market size and device counts: a market he puts at 1.39 trillion dollars, growing around 25 percent, and connections roughly doubling to 29.4 billion by 2030, carried by 5G and cloud computing. The point behind the numbers is that the devices don't just connect, they work together, which he calls intelligent connectivity, the "Internet of Everything" of his title slide.

## Four components, four jobs

The core of the talk is the anatomy:

- **Sensors** are the eyes and ears, collecting real-time data from environmental changes to operational metrics. Miniaturisation and falling prices are why they now turn up everywhere from wearables to factory machines.
- **Actuators** are the hands: adjusting a machine, dimming the lights, driving precision robotics on assembly lines and smart thermostats at home.
- **Gateways** are what Abdul calls the unsung heroes. They process data at the edge for real-time decisions, encrypt it, block unauthorised access, and filter and compress traffic so less of it has to travel to the cloud.
- **Cloud platforms** do the heavy lifting: scaling from hundreds to millions of devices and running the analytics and machine learning that produce predictive insights.

If you take one thing from the talk, take the gateway section. Most IoT architecture conversations jump from device to cloud, and the edge tier in between is where latency, cost and a lot of the security get decided. Skipping it is how you end up paying to ship every temperature reading across an ocean.

## Where it shows up

The industry examples are short: wearables in healthcare that alert a doctor before a complication, soil sensors and automated irrigation in agriculture, smart homes adapting lighting, heating and cooling to your preferences. Abdul attaches percentages to each, from lower monitoring costs to higher crop yields and energy savings; the talk doesn't cite sources for them, so treat them as the speaker's summary.

## A four-step adoption roadmap

For businesses, his roadmap is refreshingly plain:

1. **Assess needs**: find the inefficiencies IoT can fix and where automation or data insights create value.
2. **Choose components**: reliable, scalable devices that fit the goal.
3. **Implement security**: robust protocols to protect sensitive data, from the start.
4. **Analyse data**: turn raw readings into actionable insights and keep improving.

The order matters. Starting from the problem rather than the device catalogue is the difference between a pilot that ships and a drawer full of sensors.

## Who should watch

People new to IoT, product managers and business stakeholders who need the vocabulary, and engineers moving into an IoT team who want a quick mental model before the deep material. Practitioners who already run device fleets will find it high-level; the related talks below go further.

## Related Conf42 talks

- [Antoinette Hodes on why IoT devices need a zero-tolerance security architecture](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters), the security step in depth.
- [Madhu Niranjan Reddy Puduru on edge AI for smart cameras without cloud dependencies](https://www.conf42.com/Internet_of_Things_IoT_2025_Madhu_Niranjan_Reddy_Puduru_vision_edge_processing), for what gateways and edge devices can do on their own.
- [Sai Charan Madugula on software-defined networking for IoT and 5G](https://www.conf42.com/Cloud_Native_2025_Sai_Charan_Madugula_networking_iot_5g).

[Watch Abdul Hameed Mohammed's talk](https://www.conf42.com/DevOps_2025_Abdul_Hameed_Mohammed_iot_connectivity_industries)

[Watch the talk on YouTube](https://youtu.be/8KZ_Gqj-e1I).

## Watch the talk

[Intelligent Connectivity: Unlocking the True Potential of IoT in Transforming Industries](https://www.conf42.com/DevOps_2025_Abdul_Hameed_Mohammed_iot_connectivity_industries) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
