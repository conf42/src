# Eight levels of anti-bot, beaten one header at a time

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/scrapy-scrapoxy-eight-levels-of-anti-bot

In short: Fabien Vauchelles (Scrapoxy) at Conf42 JavaScript 2024 live-codes past user-agent checks, rate limits, ASN blocks, fingerprints and obfuscated JS

Every anti-bot defence is a question about whether you look like a real browser, and each answer costs you more effort than the last. At Conf42 JavaScript 2024, Fabien Vauchelles, creator and main contributor of Scrapoxy, live-coded his way through a deliberately hostile demo site, level by level, from a fake user agent to reverse-engineering obfuscated JavaScript that RSA-encrypts a browser fingerprint.

Fair warning on the event name: the spiders are Python, written with Scrapy. The JavaScript is on the other side of the fight, in the detection scripts, in Babel used to unpick them, and in Scrapoxy itself. Fabien Vauchelles said at Conf42 JavaScript 2024 that "Scrapoxy is a free and open source proxy manager", written in Node.js and Angular. Since version 4 shipped in February 2024, he says over 650 users have installed it, exchanging one petabyte of data across 55 billion requests and 6 million proxies.

## The setup

The story follows Isabella, a student who wants hotel reviews to train a travel-planning model. She stays on the legal side as he frames it: public data only, no personal details, no accepted terms and conditions, and no hammering the site. The target is his own practice site of accommodation listings and reviews, with protections stacked like levels in a video game.

## Levels 1 and 2: look like Chrome

Level 1 is a plain Scrapy spider: start requests, parse with CSS selectors, follow pagination, 50 items. Level 2 rejects the default Scrapy user agent, so he copies Chrome's. Then the site complains about a missing client hint header, the `sec-ch-ua` family that real Chrome sends to confirm the user agent, including the platform. Claim Windows in one header and the other headers had better agree.

## Levels 3 and 4: IP addresses have a résumé

Level 3 answers with HTTP 429, too many requests, which means one IP is not enough. Enter proxies, and a tidy taxonomy:

- **Datacenter proxies** on AWS, Azure or GCP: fast, cheap, reliable, and easy to spot, because the IP range maps to an autonomous system number named after the cloud.
- **ISP proxies**: hosted in datacenters but using IP addresses rented from clean ASNs such as mobile carriers or broadband providers.
- **Residential proxies**: real laptops and phones, often from apps that share the device's bandwidth, with the user's agreement, as an alternative to ads or subscriptions.

He starts Scrapoxy in Docker, adds an AWS connector, and ten instances in Dublin appear in the console within seconds. A Scrapy middleware routes traffic through Scrapoxy, which spreads requests round-robin for a 100% success rate. Level 4 then spots the Amazon ASN, so he swaps the connector for ten US ISP proxies from a commercial vendor without touching the spider. Scrapoxy also scales the instances down when the scraping session ends, which he calls a huge cost saver.

## Levels 6 and 7: the fingerprint is the test

Level 6 sees POST requests leaving the browser at intervals, carrying platform, time zone and the real user agent gathered by JavaScript. In his words: "So I cannot rely anymore on only HTTP request. Now I need real browsers." Scrapy hands the downloads to Playwright, ten Chrome sessions execute the site's JavaScript, and the items come back, slower but intact.

Level 7 checks the fingerprint for consistency: a browser in Europe/Paris coming from a US IP is a lie. Rather than change the IP, he sets the Playwright browser's time zone to America/New_York.

## Level 8: read their code

The last level encrypts the fingerprint payload and obfuscates the script that builds it. Before deobfuscating, he shows how obfuscation is done: base64-encoded strings behind a decoder function, constants to unfold, strings split into pieces, and bracket notation hiding `window.screen`. A Babel-based script reverses those steps. The cleaned output still has meaningless function names, but it shows an RSA public key and a POST of the WebGL vendor and renderer. He forges that payload in the spider, encrypts it with the key, and collects all 50 items.

His verdict on when to bother is the most useful line in the talk: deobfuscation pays off only when you need millions of requests fast. Otherwise use Playwright, "Because deobfuscating source code can take a lot of time and take a lot of energy." That is the defender's whole strategy.

## Who should watch

Anyone building scrapers, and anyone defending a site against them, since the talk doubles as a tour of what bot detection checks. It is a live-coding session, so expect terminal output and Chrome DevTools rather than slides.

## Related Conf42 talks

- Gil Zilberfeld on [Playwright in an hour](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024.
- Dmitry Vinnik on [modern web testing beyond Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium) at Conf42 JavaScript 2021.
- Allon Mureinik's Conf42 JavaScript 2024 talk on how [one request can stall a Node.js app](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention).

[Watch Fabien Vauchelles's talk](https://www.conf42.com/JavaScript_2024_Fabien_Vauchelles_23_livecoding_antiban_webscraping)

[Watch the talk on YouTube](https://youtu.be/gtQSNuWgDDg).

## Watch the talk

[Live-Coding: Master Anti-Ban & Web Scraping Techniques with Scrapoxy](https://www.conf42.com/JavaScript_2024_Fabien_Vauchelles_23_livecoding_antiban_webscraping) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
