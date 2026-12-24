# BLoC in Flutter is events in, states out, and no setState

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/bloc-events-in-states-out

In short: Abhishek Doshi (Somnio Software) at Conf42 Mobile 2022 on Flutter state management with BLoC, from widget state to a counter app without setState

Every Flutter tutorial starts with a counter app and a call to setState, and every growing Flutter app eventually regrets it. At Conf42 Mobile 2022, Abhishek Doshi, Senior Flutter Engineer at Somnio Software and a Google Developer Expert for Dart and Flutter, explains what state actually is in Flutter, why it needs managing, and how the BLoC pattern (Business Logic Components) splits the work into events going one way and states coming back.

It is an introductory talk: a good first session if you have written some Flutter widgets and keep hearing that you should use BLoC without knowing what it buys you.

## What counts as state in Flutter?

Doshi starts from the basics. In Flutter everything is a widget, and the properties of a widget are its state: the text you type into a text field is that field's state. He gives state three jobs. It holds information about the widget that can be read synchronously when the widget is built. It rebuilds the UI when you need it to, which is why setState exists. And it gives you control over the widget's lifecycle, which cuts both ways: mismanage it and the app can crash or leak memory.

State can live in one widget, one file or the whole app, depending on how you lay out the UI. That flexibility is exactly where the trouble starts.

## Why not just pass data down the tree?

His example is the one every Flutter developer hits. Two screens, passing data from page one to page two at navigation time: easy. Five screens, and page five needs something from page one: you don't want to thread it through pages two, three and four. State management gives you access to that data wherever you need it, and the same applies to the classic async case of showing a loader while an API call is in flight and updating the UI when the data lands.

He lists the options (Provider, Riverpod, Redux, RxDart, BLoC) and notes that all of them sit on Flutter's InheritedWidget under the hood. BLoC can be built by hand with streams and sinks, but the flutter_bloc package already wraps them.

## The six names you need to know

Most of the talk is a glossary, and a useful one. The core idea is a one-way loop, and the Google sign-in example makes it concrete: the UI adds a sign-in event carrying parameters such as a user id or email, the BLoC processes it (an API call, say), and sends back a success or failure state.

Abhishek Doshi said at Conf42 Mobile 2022: "event is something that you send from UI to block, and state is something that you send from block to UI".

Around that loop sit four widgets:

- **BlocProvider** supplies a BLoC instance to the widget tree. Wrapping MaterialApp gives one state for the whole app; wrap a single page instead if you want several instances of the same BLoC.
- **BlocBuilder** rebuilds the UI from the current state.
- **BlocListener** reacts to state without rebuilding, which is what you want for navigation, such as going to the home page once sign-in succeeds.
- **BlocConsumer** is builder plus listener, for when you need both.

The builder-versus-listener split is the bit worth remembering. Navigation inside a builder is a classic source of odd rebuild bugs, and the talk gives a clean rule for where each kind of reaction belongs.

## The counter app, without setState

The demo converts the default counter app to BLoC. A BlocProvider hands a counter BLoC to the home page, the event is an enum with an increment value, the BLoC maps the increment event to a new state with the incremented value, and a BlocBuilder renders that integer in a Text widget. The floating action button just adds an event. The whole file is 43 lines with formatting, and setState appears nowhere.

One caveat he flags himself: the demo uses the older mapEventToState style of the flutter_bloc API, and newer versions have simpler code, though the concept is the same. He is also candid about the cost: as an app grows, the sheer number of BLoCs, events and states can get confusing.

## Who should watch

Flutter developers who are past their first app and want a mental model of state management before choosing a package, and anyone coming from web development (he compares widgets to HTML tags). If you already ship BLoC in production, this is too basic for you; the 2022-era API in the demo is also worth noting before you copy it.

## Related Conf42 talks

- Frank Courville on [the power of state machines in Swift](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines), the same event-to-state idea on iOS.
- Joshua Arvin Lat on [state management in React, Angular and Vue.js](https://www.conf42.com/JavaScript_2021_Joshua_Arvin_Lat_State_Management_React__Angular_Vuejs) at Conf42 JavaScript 2021.
- Nicola Zaghini on [cross-platform with React Native](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform), for the other side of the cross-platform debate.

[Watch Abhishek Doshi's talk](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter)

[Watch the talk on YouTube](https://youtu.be/oaPyPrO6d80).

## Watch the talk

[Manage the blocks of your app with BLoC - Flutter](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
