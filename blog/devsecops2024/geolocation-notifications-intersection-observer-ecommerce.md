# Three browser APIs an e-commerce site should already be using

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/geolocation-notifications-intersection-observer-ecommerce

In short: Karthik Vallamsetla (Cisco) at Conf42 DevSecOps 2024 on Geolocation, Web Notifications and Intersection Observer for e-commerce, with consent done right

Telling users why you want their location is worth a 30% bump in opt-ins, according to Karthik Vallamsetla, Software Engineer at Cisco. At Conf42 DevSecOps 2024 he walked through three browser APIs - Geolocation, Web Notifications and Intersection Observer - with the e-commerce results he has seen from each, and the consent and fatigue rules that keep them from becoming creepy.

A note on scope: the abstract mentions Explainable AI and a 50% engagement boost; neither appears in the talk. What you get is a practical frontend talk drawn from his e-commerce work, where the security angle is user consent, encryption and data retention.

## Why browser APIs, and why now?

His framing is the arc from DOM manipulation (update some text, hide an element) to APIs that reach device hardware, location and offline storage, which is what made progressive web apps viable. The opening example sets the tone: real-time inventory updates for a major retailer kept availability accurate through Black Friday traffic, with a 15% reduction in cart abandonment and a 10% boost in revenue.

## Geolocation: ask nicely, and have a plan B

Use cases are the obvious ones: nearby stores with the product in stock, location-based promotions, regional recommendations. For an outdoor gear retailer, recommending hiking gear by location and local weather lifted conversion by 20%.

The best practices are the part to copy:

- Explain the ask up front. "We use your location to show nearby store inventory" is his example wording, and it is the one credited with the 30% opt-in lift.
- Use encrypted connections and don't keep location data longer than you need.
- Offer a manual fallback such as a zip code field. In one project that kept 15% of users who had denied location access.

## Web Notifications: three a day, tops

Notifications reach users when they are not on the site: price drops on wishlist items, flash sales, abandoned carts. Technically that means a permission request plus a registered service worker for the background work. A holiday wishlist sale campaign got a 25% click-through rate.

The difference between useful and uninstall-worthy is control. Let users pick the type and frequency, send at the times analytics say they engage, and cap the volume. "Limit notifications to three per day to prevent fatigue," Karthik Vallamsetla said at Conf42 DevSecOps 2024. Frequency caps cut opt-out rates by 15% in one project, and an abandoned-cart nudge sent 24 hours after browsing recovered 18% of carts.

## Intersection Observer: stop listening to scroll events

Intersection Observer tells you when an element enters or leaves the viewport, so you can lazy-load images and start animations only when something is visible, without a pile of scroll listeners burning CPU. For a fashion retailer, lazy loading through it cut page load times by 35% and lifted mobile conversion by 12%.

## Do they work better together?

That is his closing case: Geolocation spots users near a physical store, a notification tells them about an in-store promotion, and Intersection Observer animates the banner when it scrolls into view. He reports a 30% increase in foot traffic and a 20% rise in local sales.

The challenges are the usual browser ones. Use feature detection, ship fallbacks for unsupported features, and keep API calls and caching efficient; a modular architecture handled this in a global e-commerce project. On the horizon he points at WebXR for virtual showrooms, the Web Neural Network API for in-browser personalisation, and WebUSB for things like label printing.

## Who should watch

Frontend engineers and product teams in e-commerce, and anyone who has to argue for a permission prompt with legal in the room. The numbers are his own project results, presented without methodology, so treat them as directions rather than benchmarks.

## Related Conf42 talks

- Karthik Vallamsetla on [web APIs for IoT interfaces](https://www.conf42.com/Internet_of_Things_IoT_2024_Karthik_Vallamsetla_web_api) at Conf42 IoT 2024, the same toolkit pointed at devices.
- Francesco Leardini on [browser web APIs](https://www.conf42.com/JavaScript_2021_Francesco_Leardini_browser_web_APIs) at Conf42 JavaScript 2021.
- Michael Solati on [progressive web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) at Conf42 JavaScript 2020.

[Watch Karthik Vallamsetla's talk](https://www.conf42.com/DevSecOps_2024_Karthik_Vallamsetla_web_api_uiux)

[Watch the talk on YouTube](https://youtu.be/2NfLqX2szrk).

## Watch the talk

[Leveraging Modern Web APIs for Secure and Transparent UI/UX Enhancements](https://www.conf42.com/DevSecOps_2024_Karthik_Vallamsetla_web_api_uiux) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
