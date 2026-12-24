# Food delivery at scale runs on AI, with humans kept in the loop

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/cloud2025/human-ai-collaboration-food-delivery

In short: Praveen Payili of Horizonsoft Solutions at Conf42 Cloud Native 2025 on chat safety, voice ordering and ML infrastructure for food delivery, humans in the loop.

A food order touches a chat between driver and customer, maybe a phone call to a restaurant, a route and a forecast, all inside the time it takes the fries to go cold. At Conf42 Cloud Native 2025, [Praveen Payili](https://www.conf42.com/Cloud_Native_2025_Praveen_Payili_food_delivery_operations), Senior Data Engineer at Horizonsoft Solutions, walked through how AI is integrated into a food delivery platform and argued for a hybrid model where machines handle the volume and people handle the exceptions.

It's a short overview (about eight minutes) built around four systems. The platform isn't named in the talk, and the numbers come without methodology, so read it as an architecture sketch with reported outcomes.

## Why the industry needs it

Payili frames the market first: around 190 billion dollars in size with projected growth of 10.8% a year through 2030, and a large share of orders now placed from mobile. Food delivery, in his words, went from convenience to cornerstone of urban life, and AI moved from enhancing the service to reshaping how platforms operate.

## SafeChat+: moderating driver-customer messages

The first system is SafeChat+, an NLP-based communication safety layer that screens messages for inappropriate content. The figures he gives are the engineering ones you'd want: 94.3% detection accuracy, about 1,400 messages per minute at under 50 milliseconds of latency, across five major languages. He links it to a faster incident response than human moderation and to better driver satisfaction with fewer communication disputes. A moderation model sitting inline on a chat path at that latency is a real design constraint, and it's the most concrete part of the talk.

## Voice ordering, with human oversight

The second system handles phone orders with speech recognition and order processing, combining machine learning with human oversight so restaurant staff spend less time on the phone and more on service. He presents it as cutting wait times and errors.

## The data platform underneath

The third piece is the ML and data infrastructure, which he says processes 15 petabytes of real-time data daily. It feeds search ranking, AI-driven suggestions and dynamic routing. The implementation strategy he describes is data-driven: tracking over 200 performance metrics in real time, running around 800 A/B tests a month to tune algorithms, and coordinating millions of daily human-AI interactions while keeping humans in charge of oversight.

## Scaling and handoffs are the hard engineering

His technical challenges section is the part SREs will relate to. Peak load means millions of concurrent transactions per hour and terabytes of data an hour through distributed computing, with load balancing and predictive scaling to keep uptime high at peak. Multilingual intent recognition across six languages is its own problem.

The detail worth stealing is the AI-to-human handoff. He describes tens of thousands of handoffs a day and measures a context retention rate, how much of the conversation survives when a human takes over. If you run any bot with an escalation path, that's a metric you probably don't track yet, and should.

## What comes next

He closes with trends: autonomous delivery by self-driving vehicles and drones, AR/VR previews of dishes and restaurants, and personalised nutrition recommendations based on health metrics and dietary preferences. These are directions, not things the platform is shown doing.

## Who should watch

Engineers working on marketplace or logistics platforms, and anyone designing a human-in-the-loop system who wants a list of the components involved. If you want model architectures or code, this overview won't provide them.

## Related Conf42 talks

- [Transforming Supply Chain: Smart Logistics & Fleet Management through Event-Driven Microservices](https://www.conf42.com/Machine_Learning_2025_Venkata_Anil_Kumar_Nilisetty_logistics_chain_services) by Venkata Anil Kumar Nilisetty at Conf42 Machine Learning 2025.
- [A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale) by Riteek Srivastava at Conf42 Chaos Engineering 2023.
- [Building Voice AI for People Who Don't Trust AI](https://www.conf42.com/Large_Language_Models_LLMs_2026_Pavel_Shchekotov_voice_ai_trust) by Pavel Shchekotov at Conf42 Large Language Models 2026.

[Watch Praveen Payili's talk](https://www.conf42.com/Cloud_Native_2025_Praveen_Payili_food_delivery_operations) or the [YouTube recording](https://youtu.be/jHg7Fcruj0Y).

## Watch the talk

[Leveraging AI-Driven Innovation for Enhanced Food Delivery Operations](https://www.conf42.com/Cloud_Native_2025_Praveen_Payili_food_delivery_operations) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
