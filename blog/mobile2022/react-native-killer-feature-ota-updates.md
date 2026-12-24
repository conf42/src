# A native diehard's case for React Native: the killer feature is OTA updates

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/react-native-killer-feature-ota-updates

In short: Nicola Zaghini (Phorest Salon Software) at Conf42 Mobile 2022 on why over-the-air updates, not code reuse, sold React Native for 4,000 white-label apps

Code reuse is the reason everyone gives for cross-platform, and according to Nicola Zaghini it is the wrong one. At Conf42 Mobile 2022, Zaghini, Engineering Manager at Phorest Salon Software and a native mobile engineer for most of his 13-year career, told how he pitched React Native to his CTO to save a product line of thousands of white-label apps, and why the feature that sold it was over-the-air updates.

He frames it as the talk he wished he had heard four years earlier, aimed squarely at skeptical native developers.

## Why did a scalability problem need a new framework?

Zaghini spent years in the airline industry; if you have checked in for a flight on your phone, he says, there is a fair chance you used an app he built or architected. At Phorest, which makes software for hair, beauty, barber and spa businesses, he inherited a consumer product line headed for retirement. Every one of Phorest's 8,000-plus customers was eligible for its own branded native app. Now picture a single bug fix: rebuilding and resubmitting thousands of apps through two app stores. That does not scale, whatever your architecture.

## Does React Native feel native?

His first job was convincing the CTO that quality would not suffer. His argument: with React Native, users touch the real native components. A scroll view bounces like a UIScrollView because it is one; labels are UILabels, buttons are UIButtons. There is no embedded browser and no custom widgets drawn on an OpenGL canvas that feel subtly too fast. His metaphor is puppets: the native components are the puppets, the JavaScript engine is the puppeteer you never see, and the bridge is the strings.

The numbers he shows are not a proof of concept: more than 4,000 apps live in the stores, about 12,000 daily active users and around 2,000 appointments booked per day, taking payments too, with theming per brand.

## What changed for the developers?

He goes through the developer experience point by point. TypeScript, not JavaScript: typed and modern enough, he says, that Swift and Kotlin developers will not miss their old language. IDE support for debugging, completion and refactoring that he rates better than Xcode (he used AppCode back then for refactoring alone). Fast Refresh, which looks like a nice gimmick until you go back to compiling. React itself, declarative and even better with hooks. A large community for when you get stuck. His verdict made it onto a slide. Nicola Zaghini said at Conf42 Mobile 2022: "no money can convince me back to the previous way of working."

## What goes in the CTO pitch?

Quality first, then the metrics. 98% code reuse in a typical app, with platform checks rare. But reuse is not the killer feature; what it implies is. A 50% cost reduction, which he says you can push further because React is fast to build with: his product owner and designer, also from native, were shocked to find the iOS app already ran on Android. A 50% time-to-market reduction when two developers share one codebase. Full resource utilisation, since any engineer can fix any bug. Uniformity and feature parity by design, which two separate codebases rarely achieve.

Then the real differentiator. Over-the-air updates shrink lead time and raise release frequency, the two numbers behind software delivery performance. Native fixes wait days for review, even with expedited requests to Apple. With OTA, he ships mission-critical fixes in about 30 minutes: find the code, write a test, fix, QA, out. Within the store rules: no big new features over the air, but tweaks to declared features and bug fixes are fine.

## How do you build the team?

For the existing codebase, either extend it in a hybrid (brownfield) setup, replacing native chunks one at a time, or rewrite, remembering you now work at twice your usual speed. His warning: do not plan to live with the hybrid forever.

For people, you need buy-in, and you should expect both leavers and new converts. His story: during a React Native R&D spike at a previous company, his best Android engineer declared a bridging task impossible, asked for three more days, came back with a clean working solution, and later left for a company already doing React Native. He would not go back either.

The golden rule: keep experienced native iOS and Android developers on the team, because React Native has a native half to tame, and hire engineers with native experience who want to leave their comfort zone.

## Who should watch?

Native mobile developers who are sure cross-platform is a toy, and engineering managers who maintain two codebases or many branded apps. If you want a deep technical comparison of renderers, look elsewhere; this is a decision story with numbers.

## Related Conf42 talks

- Lucas Cesar Nogueira Fonseca on [updating apps and rolling out without going through the stores](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl), also at Conf42 Mobile 2022.
- Abhishek Doshi on [BLoC state management in Flutter](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter) at Conf42 Mobile 2022.
- Ahmed Tikiwa on [moving a large Android app to Jetpack Compose](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose) at Conf42 Mobile 2022.

[Watch Nicola Zaghini's talk](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform)

[Watch the talk on YouTube](https://youtu.be/fEjsyMJwBm8).

## Watch the talk

[I am only dreaming. Right?](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
