# Conf42 Mobile 2022: state machines, Compose and shipping without the store

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/mobile-2022-roundup-state-swift-compose

In short: The Conf42 Mobile 2022 roundup - 12 talks on Swift internals, Jetpack Compose, BLoC, React Native OTA updates, server-driven UI, accessibility, UX and CO2

[Conf42 Mobile 2022](https://www.conf42.com/mobile2022) went out online on February 17, 2022 with 12 talks: Android, iOS and cross-platform tracks, plus two talks about the people and the planet around the code. The recurring idea was control. Who owns your UI state, who decides when a screen changes (the app store or your own backend), and who in the team actually owns usability. The answers were refreshingly practical, and several came with a demo app attached.

All the talks are on the [event page](https://www.conf42.com/mobile2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAwojZnW_9hmiPlBcpUVFw7).

## Where does UI state live?

Three talks across three stacks answered the same question. [Frank Courville](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines) of School of Swift started with the coordinator pattern, his go-to for UIKit apps, and its weak spots: you can't easily tell the order of view controllers or test the flow. His fix was to draw the state diagram first, then translate it into Swift, with loading remote content as the example everybody has already written badly at least once.

On Android, [Ahmed Tikiwa](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose) of Luno described moving a large existing XML app to Jetpack Compose screen by screen. Views and Compose can coexist, so the migration doesn't need a big bang, and his rule for the new code was to keep composables as stateless as possible, with events handed back to the caller. In Flutter, [Abhishek Doshi](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter) of Somnio Software walked through BLoC, business logic components that map events to states, from BlocProvider and BlocBuilder to BlocListener and BlocConsumer, using the obligatory counter app.

## Can you ship without the app store?

The cross-platform track kept circling back to release speed. [Nicola Zaghini](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform) of Phorest Salon Software, a mobile engineer for some 13 years who moved to cross-platform only four years earlier, came to break some scepticism about React Native. His team runs more than 4,000 branded apps in the stores, and the killer feature for them wasn't code reuse. It was over-the-air updates. He also gave advice on teams: a hybrid brownfield approach is fine for a while, but don't plan to stay there too long, and the winning mix is engineers with strong native iOS and Android backgrounds who want to learn.

[Lucas Cesar Nogueira Fonseca](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl) of Zup Innovation took the idea further with server-driven UI: describe screens from the backend so the app can change and roll out features without a store release.

## Swift, under the hood and behind the lock

[Pawel Lopusinski](https://www.conf42.com/Mobile_2022_Pawel_Lopusinski_obscure_swift) of Glovo used the Swift Intermediate Language to explain four features that behave in non-obvious ways, including the Objective-C bridging that lets a pure Swift struct end up as an NSObject without the compiler complaining. [Julio Cesar Fernandez Munoz](https://www.conf42.com/Mobile_2022_Julio_Cesar_Fernandez_Munoz_secure_coding) of Apple Coding Academy started from the Darwin kernel and the first iPhone, which Apple thought of as a web-apps device and which already had a cryptographic coprocessor validating signed software, then moved to what iOS developers still have to add themselves.

[Ivan Besarab](https://www.conf42.com/Mobile_2022_Ivan_Besarab_iOS_background_modes_timeframes_availability) of Innit.inc gave career advice for new iOS developers in three steps (education, GitHub, first job) plus a tip worth stealing at any level: record your interviews so you can go back to any question later, and choose a good supervisor.

## Android, for everyone

[Nav Singh](https://www.conf42.com/Mobile_2022_Nav_Singh_accessibility__android) of Manulife, a Google Developer Expert for Android, covered accessibility from labelling interface controls and focus-based navigation to the XML properties that make touch targets usable, and how to test all of it. [Giovanni Laquidara](https://www.conf42.com/Mobile_2022_Giovanni_Laquidara_develop_video_editing_app_in_5_steps) of Huawei built a video editing app in five steps with the HMS Core Video Editor Kit, which supports phones on Android 7 and above, and was upfront about the long list of permissions it asks for.

## The people and the planet around the app

[Jessica Wirt](https://www.conf42.com/Mobile_2022_Jessica_Wirt_ux_unicorns_myth_of_oneperson_usability_team) of truematter argued that the UX unicorn doesn't exist. Excellent user experience takes a team across five disciplines, so the best hire is someone from one discipline who really knows UX, placed inside an existing team to spread that knowledge, not a lone fixer expected to patch everything at the end.

[Manuel Carrasco Molina](https://www.conf42.com/Mobile_2022_Manuel_Carrasco_Molina_how_devs_can_save_future_generations) of StuFF mc, a SwiftUI developer and political activist, gave the event's most unusual talk: what developers can do about CO2, from tuning code so it drains less battery and stopping automatic updates to flying less and building apps that do some good. You may not agree with all of his list, but it's hard to unsee your app on the battery screen afterwards.

## Thanks to the partners

Media partners for the event included [Manning](https://www.manning.com), [AWS](https://aws.amazon.com/), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com), [bpb online](https://bpbonline.com/), [Forte Group](https://fortegrp.com/) and [80 Level](https://80.lv).

The full lineup is on the [Conf42 Mobile 2022 page](https://www.conf42.com/mobile2022). Three weeks later the series moved to breaking things on purpose at [Conf42 Chaos Engineering 2022](https://www.conf42.com/ce2022).
