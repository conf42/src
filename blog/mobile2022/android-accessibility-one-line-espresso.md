# Android accessibility checks are one Espresso line away

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/android-accessibility-one-line-espresso

In short: Nav Singh (Manulife) at Conf42 Mobile 2022 on making Android apps accessible in XML and Compose, and testing it with TalkBack, Scanner and Espresso

Most Android teams already have Espresso tests, and most of those tests could be checking accessibility for free. At Conf42 Mobile 2022, Nav Singh, Mobile Software Engineer at Manulife (and a GDG Montreal organiser and Google Developer Expert for Android), walked through the attributes that make an Android UI usable with a screen reader, then showed how to catch the misses with TalkBack, Accessibility Scanner and a single line in your UI tests.

It is a hands-on introduction, mostly XML views with a look at Jetpack Compose, ending in a live demo in Android Studio on a mirrored Pixel.

## Why should a product team care?

Singh gives two reasons. Reach: according to the World Bank, 15% of the world's population has some type of disability, a user base many apps never considered. And versatility: accessible apps are easier for everyone, whether they are on a D-pad, a keyboard or one-handed on a bus.

On Android the main channel is spoken feedback: TalkBack reads out whatever is on screen as the user moves through it. Everything else in the talk is about making that readout make sense.

## What should you fix first?

He lists four basics.

- **Task flows.** Important tasks such as resetting a password should not hide five or six taps deep behind a drawer, settings and profile. Users leave, and leave a bad rating on the way out.
- **Touch target size.** Fancy custom views drawn at 20 by 20 dp are hard to hit. Material guidelines say at least 48 dp. Stock buttons and Material Compose components already meet it; your custom view probably does not.
- **Labels.** Images that act or inform need a content description; decorative ones should be hidden from accessibility services.
- **Focus-based navigation.** Screen readers and D-pads follow the order of elements in the XML. If your layout needs another order, define it.

## Which attributes do the work?

The XML tour is the reference section of the talk:

- `android:contentDescription` for meaningful images, and `importantForAccessibility` set to no (or a null description) for decorative ones.
- `focusable` and `screenReaderFocusable` (Android P and up) to control what TalkBack stops on, and `accessibilityHeading` (also P and up) for heading-to-heading navigation through long text like terms and conditions.
- `nextFocusForward`, plus the up, down, left and right variants, for custom focus order.
- `labelFor` to tie a TextView label to an EditText in older layouts that predate TextInputLayout.
- `accessibilityLiveRegion` for views that appear conditionally, such as a login error. Polite waits for TalkBack to finish its current sentence; assertive interrupts it.
- Marking a list item's parent as focusable so a contact row with name, surname and date of birth is read as one item instead of five.

In Compose the same ideas live in `contentDescription` and `semantics`, with properties for headings, live regions and focus order via focus requesters. His sample code is on GitHub.

## How do you test it?

Manual first: turn on TalkBack and walk the app screen by screen. Then Accessibility Scanner from the Play Store, which snapshots a screen and flags colour contrast (with the current and suggested ratio and colours), touch target size and missing labels, in a report you can share with the team. Android Studio's lint already warns about missing descriptions and contrast problems while you edit XML. Google Play's pre-launch report adds an accessibility section before release. And user testing with real people.

The automated part is the hook. Nav Singh said at Conf42 Mobile 2022: "there is only a single line of code that you need to add and there is one dependency that you need to add to your build file and you will be good to go." Enable Espresso's accessibility checks, set them to run from the root view so one narrow test still audits the whole screen, and suppress known results by matcher (a specific contrast issue on a specific view id) when you need to.

The demo is honest about how this goes. After fixing the contrast and the missing description, he reran the tests expecting green, and both failed: a Compose view still lacked a label readable by screen readers. Which is exactly the point of putting the check in CI.

## Who should watch?

Android developers who have never turned TalkBack on in their own app, and teams that want accessibility regressions to fail a build rather than reach a user. Compose-only teams will want the Compose docs alongside it, since most examples are XML.

## Related Conf42 talks

- Ahmed Tikiwa on [moving a large app from XML to Jetpack Compose](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose), also at Conf42 Mobile 2022.
- Erissa Duvall on [accessibility testing 101](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101) at Conf42 Kube Native 2023.
- Taslan A. Graham on [web accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.

[Watch Nav Singh's talk](https://www.conf42.com/Mobile_2022_Nav_Singh_accessibility__android)

[Watch the talk on YouTube](https://youtu.be/Jp54CAdSnMM).

## Watch the talk

[Accessibility in Android](https://www.conf42.com/Mobile_2022_Nav_Singh_accessibility__android) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
