# Quick Apps bring the WeChat mini program idea to Android

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/quick-apps-light-apps-no-install

In short: Martin Alvarez-Espinar (Huawei Technologies) at Conf42 JavaScript 2021 on Quick Apps, Vue-like light apps for Android that run without installation

The cheapest app install is the one that never happens. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Martin Alvarez-Espinar, Web Standards Manager at Huawei Technologies, introduced Quick Apps: light applications for Android written with web technologies and a Vue.js-style framework, which users open by scanning a QR code or tapping a link, with no marketplace detour and no install step.

It's an overview of a platform his employer backs, delivered by someone who also works on the W3C MiniApp standardisation effort. Expect concepts, architecture and capabilities, not a live coding session.

## Why light apps at all?

The friction he targets is the classic one: find the app in a marketplace, download it, install it, and lose a share of users at every step. In Asia the alternative is already mainstream. WeChat launched mini programs five years before the talk, letting developers ship games, shops and payment flows inside the super app, and "nowadays WeChat has more than 3.2 million mini programs," Martin Alvarez-Espinar said at Conf42 JavaScript 2021.

The field he maps is crowded: mini programs and mini apps from WeChat, Alipay, Baidu and 360, Facebook Instant Games, Uber Eats inside the Uber app, progressive web apps (where the browser plays super app), KaiOS apps, Apple's App Clips, Android Instant Apps, Fire OS web apps, WebAPK, and Quick Apps, which run on top of Android itself.

## A W3C standard to tame the fragmentation

At the W3C, he explains, the MiniApp work collects requirements from mini app vendors to standardise the common core: the package format, delivery and how the metadata is described, coordinated with the group behind progressive web apps so the two stay aligned. Quick Apps are one implementation of that standard.

## What does a Quick App look like to a developer?

If you know Vue, you know most of it. The framework follows the model-view-viewmodel pattern, and a page has three parts: a template using a domain-specific markup close to HTML with mustache-style data binding, a script exporting the page's data and handlers, and styles in CSS, with Less and Sass preprocessing built in. His example is a page whose button swaps a title to hello world. Virtual DOM updates keep refreshes fast.

Underneath, the platform runs two engines in separate threads: a JavaScript engine (V8) for page logic and a render engine for templates and styles. User events flow from the renderer to the logic and data flows back. A JavaScript bridge connects both to the operating system's native APIs. That split, he argues, is where the near-native performance comes from.

Built-in components cover the basics (text, span, links, inputs, forms) and native-style extras such as tabs, a drawer, swipers, pull-to-refresh, maps, camera, video and star ratings. You can write and share your own components too. The API list is long: calendar, contacts, alarms, battery level, network type, Bluetooth, Wi-Fi, local storage and databases, sharing with other apps, push notifications and running in the background, plus vendor services such as payments, accounts, ads and AI speech recognition. He also cites an estimate that a Quick App needs only 20% of the code lines of an equivalent native app.

## The product lifecycle comes with it

Much of the talk is about everything after the code. Discoverability: widgets, global search results on the device, links from websites and other apps, and listings in app marketplaces with an open button instead of install. Acquisition: one click from a banner to a running app, and one-click login if the device already has an account. Monetisation: in-app payments, ads and rewarded videos for casual games. Retention: a prompt to save a home screen shortcut, remembered state, push notifications and banners in other apps. The use cases he has in mind are task-oriented: paying for parking or checking live traffic while out and about.

## What's missing?

Reach. "So far, quick apps is only supported by Android devices, but there are billions of Android devices out there, so this is a good start," he said. The goal is a universal platform aligned with W3C standards, and he's frank that it needs more documentation, more code and examples, and a bigger community. That's the pitch for the OW2 Quick App Initiative, a vendor-neutral open source group anyone can join.

## Who should watch

Mobile and front end developers curious about the mini app model outside China, and anyone following the W3C MiniApp work. If you only target iOS, the architecture is still worth seeing next to App Clips and PWAs.

Related Conf42 talks:

- Michael Solati on [progressive web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) at Conf42 JavaScript 2020.
- Francesco Leardini on [offline web apps](https://www.conf42.com/JavaScript_2020_Francesco_Leardini_offline_web_apps) at Conf42 JavaScript 2020.
- Kilian Valkhof on [building an Electron app](https://www.conf42.com/JavaScript_2021_Kilian_Valkhof_Electron_App), also at Conf42 JavaScript 2021.

[Watch Martin Alvarez-Espinar's talk](https://www.conf42.com/JavaScript_2021_Martin_AlvarezEspinar_Quick_Apps_frictionless_UX)

[Watch the talk on YouTube](https://youtu.be/R-DoJx6AfOg).

## Watch the talk

[Quick Apps: easy coding, frictionless UX](https://www.conf42.com/JavaScript_2021_Martin_AlvarezEspinar_Quick_Apps_frictionless_UX) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
