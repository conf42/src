# Your accessibility scanner will happily pass a terrible site

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/automated-accessibility-tests-pass-bad-sites

In short: Erissa Duvall (CVS Health) at Conf42 Kube Native 2023 on why automated scanners miss most accessibility bugs and what a real test plan adds

Erissa Duvall, Accessibility Engineer at CVS Health, gave a first-principles accessibility testing talk at Conf42 Kube Native 2023, and its most memorable moment is a demo: two web pages that look identical, one built from proper semantic HTML and one built almost entirely from divs and spans, and both scoring zero issues in axe DevTools. The takeaway is blunt. Automated scanners are a useful floor, not a verdict, and a real test plan needs humans, assistive technology and users with lived experience.

It is billed as a 101 and it is one: definitions, guidelines, test-plan principles and a tour of free tools. That makes it a good first talk for any team that has just been handed an accessibility ticket and a deadline.

## What counts as a disability, for testing purposes?

Duvall frames disability as a mismatch between a person and their environment, which is a practical definition for engineers because it tells you where the bug is. She sorts the cases by type (hearing, vision, mobility, comprehension), by time (temporary, situational, permanent) and by visibility. A parent carrying a child has a situational mobility impairment; someone panicking has a temporary comprehension one. Your users hit these every day without ever filling in a form about it.

The business case comes with sources. She cites an American Institutes for Research estimate of about $490 billion in disposable income for working-age US adults with disabilities, and the CDC figure of roughly one in four people having a disability.

## Why does accessibility get a reputation for being expensive?

Because teams find the problems last. Her argument for shifting left is the same one you already accept for security and performance: a semantic mistake caught in design is a one-line change, the same mistake found in production is a rewrite.

"Usually it's not accessibility itself that's expensive," Erissa Duvall said at Conf42 Kube Native 2023. "It's the fact that people wait until the very end, find out that they've made a huge blunder, and then they're having to go back and redo everything."

## How much can automated testing catch?

Not much: she puts it at somewhere in the 30% to 37% range of accessibility issues. Scanners also test only what is on the page at that moment, so modals, frames that appear after a click, and layouts that reflow at different sizes slip through. They cannot tell whether an image should be decorative or informative, or whether its alt text means anything at all.

Hence the good-site/bad-site demo. The bad page has null alt attributes on informative images, no nav elements, no headings and a footer that is a div with a list in it. The good page has a header, meaningful alt text, two navs told apart with an aria-label, sections labelled with aria-labelledby and a proper h1-h2-h3 hierarchy. To a screen reader user, one page has a table of contents and the other is a wall of text. To axe DevTools, they are both fine.

## What does a real test plan look like?

Her principles:

- **Shift left**, into design and discussion, not just code.
- **Balance manual and automated** testing rather than trusting the green tick.
- **Nothing without us**: involve people living with disabilities early, and more than one of them, since the same condition presents differently in different people.
- **Screen reader and keyboard first**, because content that works well there tends to work with other assistive technology too.
- **WCAG as a starting point**, not the finish line. Version 2.1 underpins most regulations; AA is the usual target, and the guidelines themselves warn that chasing full AAA can create problems elsewhere.
- **Test across environments**: JAWS, NVDA and Narrator on Windows, VoiceOver on macOS and iOS, TalkBack on Android, plus multiple browsers.

For ready-made plans she points to VGAR (Visa Global Accessibility Requirements) and the Section 508 ICT Testing Baseline for Web.

## Which free tools are worth installing today?

The tour covers Chrome DevTools rendering options (vision-deficiency emulation, paint flashing), Lighthouse, the accessibility features built into Windows and macOS, the Colour Contrast Analyser from TPGI, Microsoft Accessibility Insights (browser extension, Windows app, CI pipeline option, open source), WAVE, axe DevTools, the W3C Markup Validation Service, and bookmarklets, including ANDI from the US Social Security Administration, used for Section 508 testing. For reading she recommends Inclusive Design Patterns and Inclusive Components by Heydon Pickering and Form Design Patterns by Adam Silver. The links collect on her site, corgidev.com.

## Who should watch?

Developers and QA engineers new to accessibility, and platform teams wondering what to put in the pipeline. Experienced accessibility specialists will know most of it, but the demo is a handy thing to show the colleague who thinks a Lighthouse score of 100 means the job is done.

## Related Conf42 talks

- Taslan A. Graham on [web accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.
- Raihan Nismara on [React accessibility](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend) at Conf42 JavaScript 2024.
- Gian Wild on [why accessible is easier](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than) at Conf42 JavaScript 2025.

[Watch Erissa Duvall's talk](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101)

[Watch the talk on YouTube](https://youtu.be/ZTxBUi5YBX4).

## Watch the talk

[Accessibility Testing 101](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
