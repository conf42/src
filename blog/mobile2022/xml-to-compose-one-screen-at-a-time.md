# Migrating a seven-year-old Android app to Compose, one screen at a time

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/xml-to-compose-one-screen-at-a-time

In short: Ahmed Tikiwa (Luno) at Conf42 Mobile 2022 on moving an XML app to Jetpack Compose screen by screen with ComposeView, state hoisting and lazy lists

You do not have to rewrite an Android app to get it onto Jetpack Compose. At Conf42 Mobile 2022, Ahmed Tikiwa, Senior Software Engineer (Android) at Luno, showed how he moved Up Next TV Series Manager, a side project in production on Google Play since 2015, from XML layouts to Compose one screen at a time, keeping fragments and Jetpack Navigation in place until the very end.

It is a practitioner's migration log, with the code for every screen and the gotchas he hit along the way.

## Why bother leaving XML?

Tikiwa's case against the imperative approach is the familiar one: an XML tree of widgets, `findViewById` to walk it, and manual `setText` calls to keep it in sync with state. Set a value on a node that has already been removed and you get an exception; the more views, the more maintenance. Compose replaces that with Kotlin functions that describe the UI for a given state. He quotes Monzo on how much easier code is to trace when it all lives in Kotlin, often in one file, and Twitter on collapsing a theming layer spread over several XML files into one Kotlin file.

He also admits he put off learning it. When he did, it was the official Compose pathway on the Android Developers site (quiz and badge included) plus two Udemy courses, because he learns visually.

## Which migration strategy?

The Android docs offer two: bottom-up (buttons and text views first, then their parents) and top-down (fragments and containers first, then the small pieces). Interoperability is what makes either possible: Compose code can sit next to XML, because Google knows a full overhaul is expensive.

Tikiwa went screen by screen. In each fragment's layout he deleted everything (TextViews, RecyclerViews, a NestedScrollView, the ConstraintLayout, a LinearProgressIndicator) and left a single `ComposeView` as the container. The fragment references it through data binding and calls `setContent`. Once navigation moves to Compose Navigation, the fragments and the ComposeViews go away.

## What broke?

Composition disposal. By default, Compose disposes of the composition when the view detaches from the window, and inside a fragment that is not what you want. Ahmed Tikiwa said at Conf42 Mobile 2022: "without adding this set view composition strategy, my app actually crashed." The fix is `setViewCompositionStrategy` with `DisposeOnViewTreeLifecycleDestroyed`.

Theming was the other bridge. Wrapping each screen in `MdcTheme` from the Material theme adapter reads the existing XML theme and maps it onto Compose's Material theme, so migrated and unmigrated screens look the same. Once everything is Compose, he can write his own theme files and drop the adapter.

## What does a migrated screen look like?

The search screen is the worked example. `SearchScreen` gets its ViewModel through `hiltViewModel()`, turns the ViewModel's LiveData into state with `observeAsState`, and lays out a full-screen `Surface` with a `Column`. A `Box`, Compose's FrameLayout, stacks the progress indicator on top of the results so the list does not jump when loading finishes.

The core concept is state hoisting: keep composables as stateless as possible and push state up to the caller. His rule of thumb is that state comes down and events go up. `SearchArea` takes the results plus two callbacks, `onTextSubmit` and `onResultClick`, and `SearchScreen` decides what they mean: tell the ViewModel about the query, or call the NavController to open show details. The query itself lives in `rememberSaveable`, so it survives process recreation.

The RecyclerView, adapter, view holder and item layout all disappear in favour of `LazyColumn`. The dashboard reuses one `ShowsRow` composable built on `LazyRow` for yesterday, today and tomorrow's schedule. The Trakt favourites screen uses `LazyVerticalGrid`. Small reusable pieces such as a `SectionHeadingText` keep headings consistent across the app.

## What is left?

His to-do list is honest: the toolbar and bottom app bar, Compose Navigation with `Scaffold` instead of `Surface`, replacing `observeAsState` with mutable state, animations, and tests for the composables. The app is now open source, with the migration on a feature branch. His advice is to go step by step: early composables feel like a lot of code, but once they are reusable, the next screen goes much faster.

## Who should watch?

Android developers with a large XML codebase who want to start on Compose without a big-bang rewrite. If you already write Compose daily, the ComposeView and theme adapter sections are still a useful checklist for the legacy corners.

## Related Conf42 talks

- Nav Singh on [accessibility in Android](https://www.conf42.com/Mobile_2022_Nav_Singh_accessibility__android), including Compose semantics, also at Conf42 Mobile 2022.
- Abhishek Doshi on [managing app state with BLoC in Flutter](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter), the same declarative ideas on another toolkit.
- Nicola Zaghini on [React Native and cross-platform](https://www.conf42.com/Mobile_2022_Nicola_Zaghini_dreaming_reactnative_crossplatform) at Conf42 Mobile 2022.

[Watch Ahmed Tikiwa's talk](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose)

[Watch the talk on YouTube](https://youtu.be/EF317oTdrnM).

## Watch the talk

[From XML to Compose, my journey of transforming an existing large app to Jetpack Compose](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
