# An ex-iOS developer on replacing two native apps with Flutter

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/flutter-replaced-two-native-apps

In short: Dmitry Taraev (Quadcode) at Conf42 Platform Engineering 2024 on moving from native iOS to Flutter, and two real migrations to a single codebase

Cross-platform debates usually happen between people who have only shipped one side. At Conf42 Platform Engineering 2024, Dmitry Taraev, Flutter Developer at Quadcode, brings a rarer view: six years of native iOS work (including VK Music) before switching to Flutter in 2019, and two projects where a Flutter app replaced an existing native one in the stores. His verdict is positive, with a precise list of where Flutter still hurts.

## Why go cross-platform at all?

His pitch is honest about the arithmetic. One codebase is "not two times faster because you're making one app, but still significantly faster than two separate apps," Dmitry Taraev said at Conf42 Platform Engineering 2024. It needs fewer developers, though Flutter developers are a little harder to find. The quality is reliable, but the app can look different from a native one, especially on iOS.

For product owners the bigger win is one codebase: both platforms release at the same time on the same version, instead of two teams drifting apart.

## What does a native developer gain?

- **Hot reload and hot restart.** Change a colour, a font or a layout, save, and see it almost instantly; bigger changes need a hot restart that takes seconds rather than a full rebuild.
- **Declarative UI.** He compares a Flutter `Text` widget with the imperative style iOS used before SwiftUI, and the declarative version wins on readability.
- **Modularity.** Features split cleanly into modules you can reuse across the app or across projects.
- **Everything is a widget**, Dart runs on a single thread with isolates for parallel work, and `async`/`await` makes network calls easy, with the widget rebuilt when the result lands.

## Where does Flutter still hurt?

You learn a new framework and a new language, and the job market for Flutter is smaller. You can't escape the platforms either: the bigger and older the project, the more native code you'll write. His example is App Tracking Transparency, which exists only on iOS, so you write a plugin. Expect strange bugs whenever a new iOS, Android or Xcode version ships, and SDKs with no Flutter plugin yet, although many already exist. On the product side, scrolling and some UI feel different from what iOS users expect, and he hit animation lags that he says can be worked around.

When to use it: quick MVPs, apps meant to look the same on both platforms, and the free web (and desktop) build. When to think twice: when you already have one native app and native developers, or when the app must follow Apple's Human Interface Guidelines exactly, which he considers very hard or even impossible in Flutter.

## The big migration: Yandex Pro

Yandex Pro is the app drivers and couriers use for Yandex Taxi. He joined in 2019 when a new team was hired to build the iOS app on a tight timeline. They tried React Native first, but the security department said no, so they tried Flutter, and the team liked it enough to aim at replacing the native Android app too.

The basic iOS release came in 2020. The native Android app couldn't pause, since thousands of users relied on it, so new features were built twice while the Flutter app caught up. Along the way they wrote plugins for the SDKs they needed: the Yandex Map SDK, the centre of the main screen with routing, points and layers, plus camera, audio and Bluetooth. In 2022 they reached a single codebase, and the Flutter Android build replaced the native app on Google Play. "For the users, it was just like update, but for us, it was a huge change," he said. The team grew to about 40 developers.

## The small one: Blush

The second project went the other way. Blush, an AI dating simulator, had a native iOS app and no Android app, and a three-person team. They shipped Flutter on Android first in 2023, kept building features for both the native iOS app and the Flutter app, and moved iOS users to the Flutter build in early 2024. The hard part was data: the native app used Firebase and stored a lot locally, with no backend of its own.

## What about the alternatives?

He sees Flutter as the most popular option, with React Native close behind. React Native wraps native widgets and runs JavaScript in a virtual machine, while Flutter renders with Skia and compiles to binary; JavaScript developers are plentiful, but he flags potential performance and security concerns, especially on iOS. Cordova and Ionic use HTML, CSS and JavaScript, Kotlin Multiplatform looks promising, and Xamarin has become .NET MAUI.

## Who should watch

Mobile leads deciding whether to merge two native codebases, and iOS developers wondering what they'd lose by switching.

## Related Conf42 talks

- Nicola Zaghini on [React Native and cross-platform](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform).
- Abhishek Doshi on [managing app state with BLoC in Flutter](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter).
- Siarhei Misko, at the same event, on [observability for iOS apps](https://www.conf42.com/Platform_Engineering_2024_Siarhei_Misko_observability_ios_best_practices).

[Watch Dmitry Taraev's talk](https://www.conf42.com/Platform_Engineering_2024_Dmitry_Taraev_crossplatform_development_mobile)

[Watch the talk on YouTube](https://youtu.be/anxo4yYWSeM).

## Watch the talk

[Cross-Platform Development from the Perspective of the Native Mobile Developer](https://www.conf42.com/Platform_Engineering_2024_Dmitry_Taraev_crossplatform_development_mobile) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
