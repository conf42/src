# Three browser APIs, and the conversion numbers each one moved

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/three-browser-apis-that-move-conversions

In short: Karthik Vallamsetla (Cisco) at Conf42 Internet of Things (IoT) 2024 on Geolocation, Web Notifications and Intersection Observer in real projects

Lazy-loading product images with the Intersection Observer API cut page load times by 35% for a fashion retailer and lifted mobile conversions by 12%. That is one of several project results Karthik Vallamsetla, Software Engineer at Cisco, shared at Conf42 Internet of Things (IoT) 2024, in a short, practical talk on three browser APIs that let a web app behave more like a native one: Geolocation, Web Notifications and Intersection Observer.

The examples come from e-commerce work rather than IoT devices, but the lesson travels: the browser already ships the sensors and hooks, and the craft is in asking for them politely.

## Why these three?

Vallamsetla frames the talk around how far web APIs have come. Early APIs updated text or hid an element. Modern ones reach device features, handle real-time interaction and work offline, which is what lets progressive web apps compete with native apps. One project he mentions let shoppers browse previously viewed products without a connection, which paid off during Black Friday traffic.

## Geolocation, with a plan B

For an outdoor gear retailer, his team used the user's location and local weather to recommend hiking gear suited to where they were. He reports a 20% increase in conversions.

The more interesting detail is what happened when people said no. A fallback that let users type in a zip code kept 15% of the users who had denied location access. "Always explain why you are requesting location data and ensure it's handled securely," Karthik Vallamsetla said at Conf42 Internet of Things (IoT) 2024.

## Notifications people don't hate

The Web Notifications API reaches users when they are not on the site. For an e-commerce client, price-drop alerts on wishlist items drove a 25% increase in click-through rates during the holiday season.

He is just as clear about the failure mode: too many notifications and users switch them off. His fixes are letting users set their own preferences and timing messages well. Sending reminders during lunch breaks or evenings doubled engagement in one campaign.

## The unglamorous one that pays for itself

Intersection Observer tracks when elements enter or leave the viewport, which makes it the tool for lazy loading and scroll-triggered animation without hand-rolled scroll listeners. Beyond the 35% load-time cut, he stresses that it matters most on mobile, where bandwidth and CPU are tight.

## What happens when you combine them?

For a home goods retailer, his team stacked all three: Geolocation to find users near stores, Web Notifications for in-store promotions, and Intersection Observer to animate banners as users scrolled. He reports foot traffic up 30% and local sales up 20%. In another campaign, Geolocation paired with flash-sale notifications for nearby stores raised user engagement by 30%.

## The fine print

His challenges section is short and sensible: be transparent about data and comply with regulations such as GDPR, avoid notification fatigue, and treat mobile performance as a requirement. He closes by pointing at AR, VR and AI-powered APIs as the next wave.

The numbers are reported outcomes from his projects, without the experimental setup behind them, so read them as indications of what each API can do rather than benchmarks.

## Who should watch

Frontend developers building dashboards or companion web apps for connected products, and anyone who has shipped a location prompt that everyone declined. It is a quick talk with code-free explanations; the MDN pages will give you the syntax afterwards.

## Related Conf42 talks

- Karthik Vallamsetla on [modern web APIs for secure and transparent UI/UX](https://www.conf42.com/DevSecOps_2024_Karthik_Vallamsetla_web_api_uiux) at Conf42 DevSecOps 2024.
- Francesco Leardini asking [can my browser do that?](https://www.conf42.com/JavaScript_2021_Francesco_Leardini_browser_web_APIs) at Conf42 JavaScript 2021.
- Amanda Hunter on [maximising IoT product adoption through targeted web experiences](https://www.conf42.com/Internet_of_Things_IoT_2024_Amanda_Hunter_product_web), also at Conf42 Internet of Things (IoT) 2024.

[Watch Karthik Vallamsetla's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Karthik_Vallamsetla_web_api)

[Watch the talk on YouTube](https://youtu.be/AdT_mjUFckw).

## Watch the talk

[Empowering IoT Applications: Leveraging Web APIs for Enhanced Data-Driven UI Experiences](https://www.conf42.com/Internet_of_Things_IoT_2024_Karthik_Vallamsetla_web_api) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
