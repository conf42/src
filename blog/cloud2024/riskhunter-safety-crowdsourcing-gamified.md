# Turning every plant worker into a risk hunter, with points and seasons

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/riskhunter-safety-crowdsourcing-gamified

In short: Ruslan Zaripov (KRiT) at Conf42 Cloud Native 2024 on RiskHunter, a gamified app that crowdsources industrial safety hazards from every employee

A metallurgical plant or refinery can cover more than ten square kilometres, and one safety officer with a checklist will not see every loose guard or leaking steam pipe. At Conf42 Cloud Native 2024, Ruslan Zaripov, CEO of KRiT, presents RiskHunter, his company's mobile app that turns hazard spotting into a game for every employee, and argues that bottom-up safety crowdsourcing beats top-down compliance.

It is a product talk about KRiT's own system, short and practical. It is also one of the rare talks where gamification is about keeping people alive rather than shipping more commits.

## What is wrong with conventional risk management?

He starts with a number: 5,486 fatal work injuries in the United States in 2022, up 5.7% from 5,190 in 2021, per the Bureau of Labor Statistics. Then four reasons the usual approach plateaus:

- **Static policies and procedures** that emphasise compliance over building a safety culture.
- **Periodic inspections** that are time-consuming and miss emerging or unforeseen risks.
- **Learning from the past**: analysing incidents after they happen rather than finding hazards before they hurt someone.
- **Limited employee engagement**: workers follow the rules but aren't part of the strategy.

The alternative he calls safety crowdsourcing, where every employee is a sensor. "So the focus safety is first and productivity is second," Ruslan Zaripov said at Conf42 Cloud Native 2024.

## How does the app work?

The loop is simple. Spot a risk, take a photo, add a comment and a category, and send it to the risk manager for that area. The manager validates it, creates a work order, and after the fix attaches a photo to the report. The reporter gets a notification and points. His examples include rotating equipment that got a guard and a damaged steam pipe that was repaired.

He insists the feedback step is the heart of the system: "Because if there is no feedback, then the employees, they quickly lose the interest in this application." Anyone who has filed a ticket into a void will agree.

## Which motivation works better?

RiskHunter runs two models. Material motivation trades points for prizes: vouchers, online cinema subscriptions, sports gear, gift certificates. Personal motivation uses badges and levels inspired by fitness apps, for example a medal for reporting five or more risks in a month. He says intangible rewards work better in the long term, so that is where KRiT now puts its focus.

## Hunting seasons, quests and geofenced briefs

The gamification layer has a few clever mechanics:

- **Hunting seasons** award extra points for one hazard type at a time, such as falls from height, electrical or equipment safety, so a plant can spend two weeks on electrical issues, or focus on slips after rain.
- **Competitions** between plants and between teams within a plant. He reports people getting genuinely keen to finish first.
- **Tasks** that earn points for safety training, exams and surveys, integrated with the corporate learning management system.
- **A morning safety quest** pushed as a notification: a tip, a short video or a quiz of the day, while people are fresh.
- **Location-based safety briefs**: walk into a warehouse zone and get its safety information, with a read confirmation.

Managers get dashboards of elimination ratios and trending risk types, such as slips and trips or exposure to harmful substances, and work high-priority risks first.

## Does it work?

KRiT's case figures, from one large industrial enterprise in 2021-2022: more than 22,000 users, more than 180,000 potential risks identified, more than 150,000 eliminated, and 583 risks of possible fatal injury found and removed. He claims a 25% reduction in injuries and a 50% reduction in fatal injuries. These are the vendor's own numbers, presented without a control group or methodology, so treat them as a promising case rather than a study.

## Who should watch

Anyone building internal tools that depend on voluntary participation, from incident reporting to blameless postmortems, and especially teams in manufacturing, energy or logistics. The lessons on close-the-loop feedback and rotating focus transfer neatly to software.

## Related Conf42 talks

- Courtney Yatteau on [gamification in React front ends](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend) at Conf42 JavaScript 2024.
- Vinoth Manamala on [digital twins in manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing) at Conf42 Cloud Native 2025.
- Muruga Angamuthu on [industrial IoT maintenance](https://www.conf42.com/Platform_Engineering_2025_Muruga_Angamuthu_industrial_iot_maintenance).

[Watch Ruslan Zaripov's talk](https://www.conf42.com/Cloud_Native_2024_Ruslan_Zaripov_integrating_gamification_practices)

[Watch the talk on YouTube](https://youtu.be/vkefS7WQ9oc).

## Watch the talk

[Integrating Gamification Into Daily Plant Practices](https://www.conf42.com/Cloud_Native_2024_Ruslan_Zaripov_integrating_gamification_practices) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
