# Green IoT has two halves, and your code is one of them

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/green-iot-starts-at-design

In short: Dr. Anubha Jain (IIS University) at Conf42 IoT 2023 on green IoT, from energy-efficient chips and code to sleeping sensors and carbon-aware testing

Tens of billions of connected devices mean tens of billions of batteries, chargers and future landfill entries. At Conf42 IoT 2023, Dr. Anubha Jain, Director of the School of Computer Science & IT at IIS University, splits the response into two jobs: greening of IoT, which makes the hardware and software themselves efficient, and greening by IoT, which uses devices to cut energy and waste elsewhere. Her point for engineers is that software counts: it doesn't burn energy directly, but it decides how hard the hardware works.

It is a broad survey, academic in tone, more a map of the field than a close study of any one technique. If you want a structured overview to hang your own reading on, it does that well.

## Why IoT has an environmental bill

She starts with growth: Statista's figures show connected devices tripling from 9.7 billion in 2020 to 29.4 billion by 2030, most of them consumer devices. IPv6 helps make that possible, taking the address pool from 4.3 billion to 3.4×10^38. Dr. Anubha Jain said at Conf42 IoT 2023: "So the growth of IoT does not come for free." More devices mean more energy use, more batteries, more electronics production, and so more e-waste and greenhouse gas emissions.

Her answer is not less technology but greener technology: renewable power, energy-efficient procedures, and judicious use of what's already there.

## Greening by IoT: devices that save more than they cost

The use cases cover a lot of ground:

- **Water and energy metering** for households, offices and industry, with real-time usage sent to phones.
- **Aquaculture**, where IoT tracks fish health and water conditions and predicts feeding needs to cut waste.
- **Smart buildings** with demand-driven heating, cooling and lighting, and thermostats that learn preferences. She cites a reduction of roughly 15% in New York City's overall energy consumption during the pandemic from smart lighting.
- **Telemedicine and remote health monitoring**, **smart waste routing**, **wildlife monitoring** with drones and acoustic sensors, and connected collars for livestock.
- **The Internet of Energy**, where real-time consumption data lets grid operators forecast peaks and adjust supply.

## Greening of IoT: the hardware, then the code

On the device side, she describes a lifecycle of green design, production, deployment and disposal, with recyclability planned from the start. Chip design matters most: integrating sensors and processing on a single chip, and splitting processors into low- and high-compute cores with a scheduler that puts each task on the cheaper one.

Software gets the most interesting section. Applications should be hardware-, carbon- and energy-efficient, reduce network distance and spread carbon awareness. Language choice is part of that: she cites research comparing 27 programming languages on ten problems for energy, speed and memory, where C came out as one of the most energy-efficient.

Testing is the part most teams never think of. Every test run burns CPU time, so a near-zero-defect suite has a carbon footprint. Her suggestions: run tests on demand in virtualised cloud environments instead of dedicated rigs, select tests smartly rather than running everything, and shift testing left so bugs get caught before they cost repeated runs.

## The rules that apply to any device you ship

Her list of principles reads like an embedded engineer's checklist with a sustainability label:

- Turn off what isn't needed: sleep scheduling for sensors.
- Send only the data that's needed: predictive data delivery.
- Shorten the data path with smarter routing.
- Trade processing for communication, with data fusion.
- Use advanced communication such as MIMO.
- Prefer renewable power: solar, wind.
- Raise awareness with smart metering and notifications.

She extends this to the enabling tech too: smaller RFID tags made of biodegradable material, battery-free wireless sensor networks with energy harvesting, M2M links at minimum transmit power, and virtualised, smaller data centres.

Her future-research list focuses on energy harvesting, low-power chipsets, better energy storage (including printed and polymer batteries) and energy-efficient routing.

## Who should watch

Students and engineers new to sustainable computing who want the whole field in one sitting, and teams building battery-powered fleets looking for a checklist. If you already know the green software literature, skip to the testing and principles sections.

## Related Conf42 talks

- Olivier Bierlaire on [the CO2 your cloud emits](https://www.conf42.com/Internet_of_Things_IoT_2023_Olivier_Bierlaire_your_cloud_emits_co2) at Conf42 IoT 2023.
- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.

[Watch Dr. Anubha Jain's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Dr_Anubha_Jain_green_sustainability_smart_living)

[Watch the talk on YouTube](https://youtu.be/ArI9QsjGVLs).

## Watch the talk

[Green IoT: Transforming the World for Sustainability and Smart Living](https://www.conf42.com/Internet_of_Things_IoT_2023_Dr_Anubha_Jain_green_sustainability_smart_living) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
