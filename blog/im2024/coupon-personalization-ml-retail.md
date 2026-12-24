# Stop sending pineapple coupons in winter, says the ML

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/coupon-personalization-ml-retail

In short: Anandakumar Kumaravelu (SADA, An Insight company) at Conf42 Incident Management 2024 on machine learning that personalises retail coupons per customer

Every weekly flyer is a broadcast to an audience that mostly does not care. Anandakumar Kumaravelu, a senior cloud engineer at SADA, An Insight company, used his Conf42 Incident Management 2024 talk to make the case for replacing it with coupons built per customer from purchase history, browsing behaviour and context, and to walk through the four model families that do the work.

Honest scope first: despite the event, this is a retail marketing talk, not an incident management one. It is also high level, light on architecture and heavy on examples, several of them from his own shopping trips.

## What is wrong with the flyer?

His examples are relatable. A buy-two-get-one deal on pineapples in winter exists because the store is overstocked, not because you want pineapple. A shampoo-and-conditioner bundle is useless if you buy one brand of each, or buy herbal shampoo online. Generic offers serve the store's inventory, so shoppers learn to ignore them.

The alternative uses data the store already has. Loyalty numbers, phone numbers and app sign-ups tie every receipt to a person. Six months or a year of receipts says which wine you buy every month, so the offer can be a discount on that wine, or on the chips that usually go home with it. "So rather than a very generalized discounts and offers, we want that customer to take leverage on what he has purchased on his history," Anandakumar Kumaravelu said at Conf42 Incident Management 2024. He says he has built this for a retailer himself and calls the project a success, without naming the client.

## Which data goes in?

Five kinds: purchase history and frequency (he would collect at least three years), browsing behaviour on the site and app, demographics such as age, gender and location, contextual data like time of day, device and nearest store, and social media activity. Age matters for more than targeting: an under-18 or under-21 shopper should never be offered alcohol, whatever they search for.

## Four model families do the work

- **Collaborative filtering** suggests items liked by similar customers, for example people in the same age band.
- **Content-based filtering** recommends products similar to what this customer already bought.
- **Deep learning** finds non-obvious patterns. His example is seasonal: customers who buy groceries also buy cold medicine in winter, which he connects to supermarkets opening in-store pharmacies, and tired shoppers to the sandwich counter inside the store.
- **Natural language processing** reads reviews and feedback for sentiment and preferences.

## What does it buy you?

He cites a 37% increase in coupon redemption, a 22% boost in customer retention, and conversion rates up to 150% higher in some cases, plus cheaper marketing because offers go only where they are relevant. No source or methodology comes with those figures, so read them as directional. The industry examples are the familiar ones: Amazon's recommendation engine, which he says drives 35% of its sales, Netflix's personalised recommendations, credited with saving it $1 billion a year in churn, and Sephora's Virtual Artist app, where users try 50 looks per session on average.

The best anecdote is his own. After a $50 shop, the receipt offered a free slice of pizza at the food counter just as he was planning to go and buy lunch. That is the real-time offer he expects to become normal: tied to what you just did, not mailed for next week.

## Where does it go wrong?

He spends real time on the risks. Personalisation needs sensitive data, and a diabetic customer who tells the app should get no cake coupons, and should never have that fact leak. GDPR and CCPA compliance is the floor. Models carry bias: a vegan professor friend of his gets meat offers and is offended every time. Over-personalised offers feel invasive, so customers need transparency and control over their data. And the infrastructure, data cleaning and skilled people cost real money before the first coupon prints.

## Who should watch

Engineers and data people starting on a recommendation or loyalty project who want a plain-language overview of the moving parts. If you came to Conf42 Incident Management for outages, skip this one.

## Related Conf42 talks

- Sravan Yella on [ethical AI in marketing](https://www.conf42.com/Incident_Management_2024_Sravan_Yella_45_ethical_marketing_innovation) at the same event.
- Vedant Agarwal on [personalization and ranking systems](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems) at Conf42 Chaos Engineering 2025.
- Vishal Khadake on [NLP and sentiment analysis](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language), also at Conf42 Incident Management 2024.

[Watch Anandakumar Kumaravelu's talk](https://www.conf42.com/Incident_Management_2024_Anandakumar_Kumaravelu_4_ai_retention_personalization)

[Watch the talk on YouTube](https://youtu.be/-bnNOBGmaoY).

## Watch the talk

[Leveraging AI-Driven Insights for Incident Management: Enhancing Customer Retention through Strategic Personalization](https://www.conf42.com/Incident_Management_2024_Anandakumar_Kumaravelu_4_ai_retention_personalization) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
