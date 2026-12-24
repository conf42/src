# In utilities, AI predicts the transformer failure and humans decide

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/utilities-ai-predicts-humans-decide

In short: Rajesh Kolli (ykunt inc) at Conf42 JavaScript 2024 on pairing AI with human expertise for predictive maintenance, smart meter data and customer service

Nobody wants a neighbourhood outage because a transformer quietly wore out. At Conf42 JavaScript 2024, Rajesh Kolli of ykunt inc made the case that utilities get the most from AI when it does the forecasting and data crunching (failing equipment, odd consumption, 2am billing questions) while people keep the judgment calls.

It's an overview talk about the utility sector rather than a coding session; JavaScript appears mainly as the layer behind dashboards and customer apps. The recording also cuts off a little before the end.

## Why are utilities moving now?

Kolli's observation is that utilities usually adopt technology late, long after other industries, and that this has changed because customers changed. People expect to see their bill, their consumption and their rates on a phone in real time, and they are signing up for rebate, time-of-use and net metering programmes as they move to clean energy. Add the pressure for reliability and sustainability, and the sector needs both faster data processing and better customer service.

His mention of JavaScript is concrete in one place: business intelligence dashboards, with WebFOCUS as the example of a tool where JavaScript carries the user experience.

## Where does AI pay off first?

**Predictive maintenance.** Machine learning models predict transformer failures and optimise maintenance schedules, so the outage never happens. The same approach catches meters that stopped sending reads, which otherwise leaves customers staring at stale usage data.

**Customer service.** Chatbots provide 24/7 support for routine questions such as how to find a bill or usage history, suggest energy-saving tips and point customers at programmes like net metering or time-of-use. Humans take the complex cases. Kolli is enthusiastic here, suggesting a chatbot could largely replace a phone team and quoting near-perfect accuracy without a source; treat that as opinion.

**Data management.** Smart meters and sensors produce large volumes of data in real time. Cloud and AI let a utility scale storage and compute on demand instead of growing its on-premises infrastructure, then use the data to optimise distribution, decide when to shift loads, integrate renewables and spot anomalies. Water is his favourite example: unusual consumption from a commercial customer, or a diversion, can be caught before the bill turns into a dispute ticket. He also mentions monitoring for grid security when buying power from markets such as the Southwest Power Pool.

## What is the human for?

This is the thread that holds the talk together. AI processes and suggests; people validate. As Rajesh Kolli said at Conf42 JavaScript 2024: "Human professionals validate AI recommendations, ensuring that critical judgments and ethical concerns are addressed." Human experts also supply context when something unexpected happens, which in a utility is most days with weather in them.

The economics follow: analysts and service staff stop hunting anomalies by hand and make faster decisions on AI recommendations. The catch is skills. He expects continuous training in data literacy and in interpreting AI output to become part of the job.

## What did the Catapult Project show?

His case study is the Catapult Project with a public utility in Kansas: AI-driven edge computing processes smart meter and sensor data in real time so anomalies get an immediate response, and AI-enhanced customer service brings proactive, personalised interactions. The reported outcome is higher customer satisfaction; no figures are given.

## What comes next?

Three trends: edge computing for real-time grid decisions, deep learning and reinforcement learning for better load forecasting and failure prediction, and autonomous systems such as drones and self-healing grids that keep crews out of dangerous work during outages. He uses the 2021 Texas grid failure as the motivating example for forecasting demand before it overwhelms supply.

## Who should watch

Developers starting work for a utility, or building dashboards and customer apps on top of meter data, who want a tour of where AI is being applied in the sector. Engineers looking for model architectures or measured results will want a more technical talk.

## Related Conf42 talks

- Harika Chebrolu on [AI and the energy industry's green transition](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition).
- Gokul Balaguruswamy Naidu on [IoT data security](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security).
- Ram Meka on [JavaScript and AI in dialysis care](https://www.conf42.com/JavaScript_2024_Ram_Meka_54_ai_healthcareinnovation), another domain-first talk at the same event.

[Watch Rajesh Kolli's talk](https://www.conf42.com/JavaScript_2024_Rajesh_Kolli_53_ai_utilityoperations)

[Watch the talk on YouTube](https://youtu.be/X1yBqzpnd28).

## Watch the talk

[AI and Human Expertise: Transforming Utility Operations with JavaScript-Driven Innovations](https://www.conf42.com/JavaScript_2024_Rajesh_Kolli_53_ai_utilityoperations) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
