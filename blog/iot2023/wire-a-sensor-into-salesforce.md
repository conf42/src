# You don't have to replace the CRM to give it a sensor

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/iot2023/wire-a-sensor-into-salesforce

In short: Mayank Aggarwal (CG Infinity) at Conf42 IoT 2023 on wiring a current sensor into Salesforce, Slack and Azure DevOps with plain API calls.

Enterprise software has a blind spot: it cannot see the room it runs in. At Conf42 IoT 2023, Mayank Aggarwal, Senior Software Engineer at CG Infinity, shows how little it takes to fix that. A NodeMCU board and a current sensor feed readings into Salesforce, post an alert to Slack and open a ticket in Azure DevOps, all through ordinary HTTP calls and without touching what those systems already do.

It is a live demo talk, and it is a small-scale one: a home-built "miniature smart energy meter" standing in for what a retail energy company might deploy. That is the point. The pattern is what you take away, not the hardware.

## Why bother connecting IoT to enterprise software at all?

Aggarwal starts from a limitation: "the biggest limitation of a software application or an enterprise application is that they cannot interact with the physical world standalone." Monitoring a machine's temperature, for example, is impossible without some sensor or actuator in the loop.

His list of payoffs is short and honest: less manual effort, better data collection that feeds analytics and forecasting, and a better customer experience as a result. He gives no figures, and neither does this post.

## Which myths stop enterprises from trying?

He names three he has met in real organisations: that you must move off your legacy systems, that it means big changes to your IT infrastructure, and that maintenance will be heavy. His answer to the last one is the most careful. Maintenance depends on how complex the architecture is; a simple system stays cheap to keep, and a complex one does not. The demo is there to take down the first two.

## What did the demo actually wire up?

The hardware is a NodeMCU, a Wi-Fi enabled microcontroller, and a current sensor measuring the current across a load. Three integrations hang off it:

- **Salesforce.** He wrote a REST resource class in Apex. The NodeMCU makes a GET call to its endpoint with the reading as part of the URL, and the Insert Usage method stores it as a record on a custom usage object. On screen, new readings appear in the org as the meter reports them. The account name is hard-coded to his own, which is fine for a demo.
- **Slack.** He enabled incoming webhooks on a small alert app installed in an IoT channel. When the board decides something is wrong, it POSTs to the webhook URL. A flag stops the message being sent more than once.
- **Azure DevOps.** The board calls Microsoft's work item API with an authorization header and a payload whose title is "current sensor failure", which creates a support ticket in the named project.

## How does the board know it failed?

This is the neat bit. When the sensor is unplugged, the analog reading drops below forty. So the firmware treats values above forty as normal usage to forward to Salesforce, and values below forty as a hardware failure worth a Slack message and a ticket. He pulls the sensor out on camera and the Slack message and the ADO work item turn up. It is a crude threshold, and he does not pretend otherwise, but it makes the failure path testable in thirty seconds.

## What is the takeaway?

His closing claim is that a thin layer of API calls in the middle is enough: the existing systems get new pieces of code and new functionality, "with minimal or no code changes in the existing functionalities". The hardware side needs some upkeep; the software side, in his experience, does not need much.

Treat it as a first-principles walkthrough, not a production design. Credentials sit in the firmware, and there is no queueing, retry or device management. Those are the questions you would add on the way from demo to fleet.

## Who should watch

Salesforce, Slack or ADO developers who have been handed an IoT project and wonder where to begin, and IoT people who need to explain to an enterprise team why integration is mostly HTTP. If you already run a device fleet, skip it.

## Related talks

- [Every real IoT system is wired and wireless at once](https://www.conf42.com/blog/iot2023/iot-is-always-wired-and-wireless), on protocol choices for the device side.
- [Testing IoT end to end means mocking the probe, not the patient](https://www.conf42.com/blog/iot2023/mock-the-probe-not-the-patient), on how to test a pipeline like this one.
- [When AI meets IoT, a hack stops being a website outage](https://www.conf42.com/blog/iot2023/aiot-hacks-hurt-people-not-websites), for what the hard-coded credentials would cost you.

[Watch Mayank Aggarwal's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Mayank_Aggarwal_accelerate_enterprise_technology) or [see the whole Conf42 IoT 2023 lineup](https://www.conf42.com/iot2023).

[Watch the talk on YouTube](https://youtu.be/TvFVcNiqspk).

## Watch the talk

[Accelerate Enterprise Technology with IoT](https://www.conf42.com/Internet_of_Things_IoT_2023_Mayank_Aggarwal_accelerate_enterprise_technology) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
