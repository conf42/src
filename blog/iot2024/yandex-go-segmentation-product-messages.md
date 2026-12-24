# The taxi ride is the targeting signal - Yandex Go's segmentation lessons

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/yandex-go-segmentation-product-messages

In short: Aliaksandr Zhastkou (Yandex) at Conf42 Internet of Things (IoT) 2024 on ML and location segmentation that turns product messages from spam into service

Product messages only work when they reach the person who needs them right now. Aliaksandr Zhastkou, Product Owner at Yandex working on the Yandex Delivery service, showed at Conf42 Internet of Things (IoT) 2024 how ML scoring and location-based segmentation in the Yandex Go super app turned a hard sell (getting taxi riders to use delivery) into a 14% lift in orders.

The talk is a tour of modern product communications for people who build or buy them: what CRM communications are, where AI tools now help, and how to segment without spamming. The Yandex Go case is the part worth the time.

## What counts as product communications?

Zhastkou defines them as everything that connects customers with the value of the product: emails, SMS, push notifications, chatbots, product recommendations, social media and, increasingly, notifications on IoT devices. His first thesis is that CRM communications are communications built on customer data, so you decide what to offer, to whom, when and through which channel from real information rather than hypotheses.

He brings credentials: more than seven years in product communications, a part in growing Yandex Delivery to over 18 million users in four years, and a service that now operates in 22 countries. He also opens with a stack of third-party figures, such as McKinsey's estimate that 35% of Amazon's revenue comes from AI-based recommendations and that 80% of customers expect personalised experiences.

## Where AI tools already do the CRM marketer's job

The process he describes runs from data collection and segmentation through strategy and creative work to testing and performance analysis, and large CRM vendors now automate chunks of it. He walks through Salesforce Einstein (lead prioritisation, segmentation, predicting customer needs) and HubSpot's AI features (content generation, automated workflows, predictive lead scoring, NLP chatbots). Two chatbot cases follow: Sephora's Virtual Artist on Facebook Messenger and Kik, with an 11% increase in makeover bookings, and Luxury Escapes, which reported a 3x conversion rate with an AI chatbot built with Master of Code.

## Segment for a business goal, not for its own sake

"There can be a million of segmentations. The main thing is the business goal," he says. His three example goals: personalise to raise the effect of a message, cut acquisition cost by keeping expensive channels like SMS for the right people, and reduce spam when a service has more products than any one user cares about.

The toolbox covers demographic, geographic, psychographic, technographic, behavioural, interest-based and value-based segmentation, plus two multi-vector models Yandex uses: RFM (recency, frequency, monetary) and NPS combined with customer value.

## The Yandex Go case: riders who might need a courier

The business task is converting taxi users into delivery users, and it has two problems. Delivery shares the super app with Yandex Food and Yandex Market, so nobody can message every user without spamming them. And most people need a courier only occasionally, when they forgot something at work or want to send a friend a book.

Step one is ML scoring to pick users most likely to need delivery soon; such scores can also forecast the next order, churn or the best time to send. Step two is location: if you take a taxi to a hardware store, the app suggests a cargo service for heavy purchases during the ride, and five minutes after arrival a push notification repeats the offer. That segmentation increased orders by 14%, he reports.

IoT shows up in the same role, as a source of usage data: smart speakers such as Amazon Echo and Google Nest and fitness trackers such as Garmin and Fitbit, which he credits with up to 50% higher email open rates and 25% better retention respectively.

"Every segmentation strategy should align with a clear business goal," Aliaksandr Zhastkou said at Conf42 Internet of Things (IoT) 2024. His homework list for the year ahead: generative AI, voice search, omnichannel personalisation and AR-powered products.

## Who should watch

Product managers, growth and CRM teams, and engineers building notification systems who want the reasoning behind a targeting rule.

## Related Conf42 talks

- Elena Budnik (PapaFinance) on [IoT and CRM for proactive customer service](https://www.conf42.com/Internet_of_Things_IoT_2024_Elena_Budnik_crm_service).
- Daria Novosad (Tele2) on [where to find ideas for new IoT products](https://www.conf42.com/Internet_of_Things_IoT_2024_Daria_Novosad_product_growth).
- Amanda Hunter (Salesforce) on [IoT product adoption through targeted web experiences](https://www.conf42.com/Internet_of_Things_IoT_2024_Amanda_Hunter_product_web).

[Watch Aliaksandr Zhastkou's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Aliaksandr_Zhastkou_technology_product_communication)

[Watch the talk on YouTube](https://youtu.be/U9tA1muZI0A).

## Watch the talk

[New technologies in product communications](https://www.conf42.com/Internet_of_Things_IoT_2024_Aliaksandr_Zhastkou_technology_product_communication) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
