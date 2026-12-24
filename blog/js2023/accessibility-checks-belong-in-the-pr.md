# Put axe-core in your Playwright suite and let the PR fail

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/accessibility-checks-belong-in-the-pr

In short: Taslan A. Graham (CradleApps) at Conf42 JavaScript 2023 on wiring axe-core into Playwright tests and running accessibility checks on every pull request

Most accessibility bugs are boring: an image without alt text, grey text on a grey button, a page with no title. Boring is exactly what a machine is good at catching. At Conf42 JavaScript 2023, Taslan A. Graham, web developer at CradleApps, walks through the case for accessibility, the WCAG principles behind it, and then a hands-on setup that runs axe-core inside Playwright tests and on every GitHub pull request.

## Why bother, beyond doing the right thing?

Graham's list is the one to send to a sceptical product manager. Accessible software is inclusive and works with assistive technologies such as screen readers. It widens your user base. Much of it improves things for everyone: alt text helps every user, not just those with visual impairments. It helps SEO, since practices like a title on every page and alt text on images are things search engines reward. And in some countries it is a legal requirement.

The standard behind all of it is the W3C's Web Content Accessibility Guidelines (WCAG), built on four principles. Perceivable: text alternatives for non-text content, captions for multimedia, content that survives a screen reader. Operable: everything reachable from the keyboard, enough time to read, nothing that might trigger seizures. Understandable: readable text, predictable behaviour, help avoiding and correcting errors. Robust: compatibility with present and future tools, properly nested elements, a name, role and value for non-standard components.

## The usual suspects

The common failures are a checklist you can run against your own app tonight: missing alt text (he cites WebAIM's finding that 31.3% of home page banners lacked it), poor colour contrast, a heading hierarchy that jumps around and confuses screen reader navigation, missing ARIA attributes, form inputs without labels, pages you can't drive from a keyboard, and layouts that fall apart on mobile.

## Does automation replace manual testing?

No, and he is clear about it. Taslan A. Graham said at Conf42 JavaScript 2023: "It is important, though, to note that automated accessibility testing is not a replacement for manual test, but it should be used in conjunction with manual testing for a more holistic testing experience." Automation is for the tedious, common issues (ARIA attributes, alt text, contrast, landmark labels, page titles); humans catch the rest.

## The setup, step by step

The demo starts from a small website with deliberate problems. He installs `@axe-core/playwright`, the package that makes the axe-core engine available inside Playwright, then runs `npm init playwright@latest` (JavaScript, default test folder, no GitHub Action, browsers installed later in CI). The generated `playwright.config.js` gets switched to ESM, the HTML reporter is kept, and the default projects run the tests on Chromium, Firefox and WebKit.

The test itself is short. Navigate to the home page, create an `AxeBuilder` with the current page, call `analyze()`, and expect the violations to be an empty array. `npx playwright test` prints the issues and opens the HTML report. Each violation carries a description, a rule ID you can look up in the axe-core rule list, an impact level and a help URL. The contrast finding shows the foreground and background colours, the required 4.5:1 ratio the page falls short of, and the exact anchor element that failed. A missing `<title>` comes back with an impact of serious.

## From local test to a PR check

The last step is a GitHub Actions workflow triggered on pull requests: Ubuntu, Node 18, install dependencies, start the server, run the tests. Push it, and the accessibility report shows up on the PR with the same rule IDs, impact levels, offending HTML and help links. Once the backlog of issues is fixed, he suggests making the check required so nothing merges with new violations. That bit isn't demoed, but it is one checkbox in the repository settings.

## Who should watch

Front-end developers who know they should test accessibility and haven't started, and teams already on Playwright who can add this in an afternoon. It is a beginner-friendly talk: the first half is the why and the WCAG basics, the second half is the code.

## Related Conf42 talks

- Gian Wild on [accessible JavaScript being easier than you think](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than) at Conf42 JavaScript 2025.
- Raihan Nismara on [React accessibility essentials for front-end developers](https://www.conf42.com/JavaScript_2024_Raihan_Nismara_52_react_accessibility_frontend) at Conf42 JavaScript 2024.
- Gil Zilberfeld on [Playwright in an hour](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024.

[Watch Taslan A. Graham's talk](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore)

[Watch the talk on YouTube](https://youtu.be/34LgjCjWoy4).

## Watch the talk

[Automated Web Accessibility testing with playwright.js and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
