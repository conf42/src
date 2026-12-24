# Stop printing pineapple coupons for people who bought one yesterday

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/ai-coupon-personalization-retail-retention

In short: Anandakumar Kumaravelu (Sada Systems, Inc) at Conf42 JavaScript 2024 on AI-personalised coupons that use purchase history to replace blanket retail offers

Everyone has picked up a flyer promising a free third pineapple the day after buying pineapples. At Conf42 JavaScript 2024, Anandakumar Kumaravelu of Sada Systems, Inc, a cloud and AI/ML consultant working with Google Cloud, made the case for replacing those blanket offers with coupons generated per customer from purchase history, browsing behaviour and context.

Be clear about the scope before you press play: this is a business-level talk about personalisation strategy. Despite the event and the title, there is no JavaScript in it, and no model code. He says so himself near the end: "I am not going very technical on how the, how, what are the algorithms is all being used."

## What is wrong with the paper coupon?

His framing is the shopper's frustration. The discount is on shirts the day after you bought a shirt, on beer when you don't drink, and never on the thing you came in for. The retailer pays for the advertising either way, and most of it lands on the wrong people. The ad budget, in other words, has a very poor hit rate.

The fix is old-fashioned salesmanship done with data. "You cannot sell something that customer won't buy," Anandakumar Kumaravelu said at Conf42 JavaScript 2024.

## Which data drives a personalised coupon?

The talk splits the system into data collection, machine learning models that find patterns, predictive analytics, and a real-time decision engine. The inputs are the usual four:

- **Purchase history.** Apples every month means an apple offer, and maybe pears.
- **Browsing behaviour.** Pages visited, time on site, products viewed.
- **Demographics.** Age, gender, location; a cold climate suggests wool.
- **Context.** Time of day, device, and where you are right now, such as a few blocks from a store with a deal in it.

Predictive modelling then forecasts which offer suits each segment, including discount level, category and timing. His example: if you buy a birthday cake every October, send the cake discount in October. Timely relevance is the whole point; nobody needs firewood coupons in July.

## Do the numbers hold up?

He quotes the industry figures that tend to travel with this topic: a 37% increase in coupon redemption rates, loyalty up by as much as 22%, Amazon's recommendation engine credited with around 35% of total sales, and Netflix saving an estimated $1 billion a year by using personalisation to reduce churn. They are presented as cited industry figures, not results from his own projects, so read them as the motivation rather than a benchmark.

The KPIs are more useful for anyone building this: click-through rate and time on page for engagement, conversion of personalised offers against non-personalised campaigns, redemption rate, and customer lifetime value, all benchmarked against the traditional coupon run.

## Where does personalisation go wrong?

The challenges section is the most practical part. Data privacy comes first: personalisation can touch health information (do not push sugar deals at a diabetic customer), so GDPR and CCPA apply and the data use must be transparent. Algorithm bias needs regular audits, which he suggests every three to six months. Over-personalisation feels invasive, so customers should be able to switch off suggestions for products they no longer want. And the infrastructure and AI skills required are a real barrier for smaller retailers.

He closes on the future: finer-grained targeting, AR shopping where the coupon appears in your glasses, and asking a voice assistant whether there is a discount before you buy.

## Who should watch?

Product managers and marketing engineers who want a plain-language map of coupon personalisation, its KPIs and its ethical traps. Developers looking for implementation details or JavaScript will not find them here.

## Related Conf42 talks

- Anandakumar Kumaravelu gave a talk on [AI, retention and personalisation](https://www.conf42.com/Incident_Management_2024_Anandakumar_Kumaravelu_4_ai_retention_personalization) at Conf42 Incident Management 2024.
- Lakshmi Narayana Gupta Koralla on [hyper-personalisation](https://www.conf42.com/Machine_Learning_2025_Lakshmi_Narayana_Gupta_Koralla_hyper_personalization) at Conf42 Machine Learning 2025.
- Jubin Thomas on [a scalable microservices backend for e-commerce](https://www.conf42.com/JavaScript_2024_Jubin_Thomas_30_scalablebackend_microservices_ecommerce) at Conf42 JavaScript 2024.

[Watch Anandakumar Kumaravelu's talk](https://www.conf42.com/JavaScript_2024_Anandakumar_Kumaravelu_6_aipersonalization_customerretention)

[Watch the talk on YouTube](https://youtu.be/7nDxYJnxE50).

## Watch the talk

[Revolutionizing Promotional Strategies with AI-Driven Personalization in JavaScript Ecosystems: A Case Study on Customer Retention](https://www.conf42.com/JavaScript_2024_Anandakumar_Kumaravelu_6_aipersonalization_customerretention) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
