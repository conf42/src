# Playwright finds your locator when you use it, not when you write it

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/playwright-locators-fixtures-api-axe

In short: Gil Zilberfeld (TestinGil) at Conf42 JavaScript 2024 on Playwright from zero, with getByRole, auto-waiting locators, API checks, axe and fixtures

Coming from Selenium, the strangest thing about Playwright is that you can write a locator for a message that won't exist until two pages later, and the test still passes. At Conf42 JavaScript 2024, Gil Zilberfeld, CTO and CEO of TestinGil, gave a live-coded introduction to Playwright against a small registration app, covering locators, auto-waiting, isolation, codegen, API checks, accessibility scans and fixtures, and ended with sober advice for teams already invested in Selenium or Cypress.

It is pitched at people new to web automation, but the parts on locator evaluation and fixtures will save experienced testers some confusion.

## What makes Playwright a test framework and not just a driver?

His history: Puppeteer started inside Google, stalled, and Microsoft took the know-how and people behind it to build Playwright, launched in 2020. The difference he stresses is scope. Selenium does automation and lives inside someone else's test framework. Playwright identifies tests, registers and runs them, reports and ships its own assertions. It comes in JavaScript, Java, C# and Python, installs via npm plus a one-off browser download, and drives Chromium, Firefox and WebKit.

The config file sets `testDir`, a `baseURL` (so `page.goto('/')` reads cleanly), projects per browser, and `webServer`, which starts a local server for the run if it can't find one already running, then shuts it down.

## Why prefer getByRole over test IDs?

Because users don't see test IDs. A button might be an HTML button, an image or a Material UI component; `getByRole('button')` finds it the way a person would. `getByText`, `getByLabel`, placeholder and alt text come next. Test IDs work but are planted by developers and can break. CSS and XPath are still available through `page.locator`, which he calls the third and fourth languages you need to know after regular expressions.

## Locators are lazy, and that's the trick

A Playwright locator is a reminder to look later, not a handle to a DOM node, so the stale element errors of Selenium don't happen. He moves the line defining the thank-you message above the navigation, runs the test, and it still works. "So locators are always calculated at the point where they are used," Gil Zilberfeld said at Conf42 JavaScript 2024.

The same design gives you auto-waiting. Every action is a message to another process, so assertions retry until a timeout, five seconds by default. Most failures you'll see are therefore timeouts, not mismatches; he injects a `toBeHidden` on a visible title to show what that looks like. Error messages that appear only after a click can be declared up front and asserted when they matter.

## Beyond the browser: isolation, API checks and axe

Each test gets a fresh incognito context: no cache, no cookies. You can still open two pages in one context or two browser contexts in one test, which Cypress, running inside the browser, can't. Codegen (`npx playwright codegen`) records clicks into code, but the output uses placeholder locators, repeats itself and ignores `baseURL`, so treat it as a prototype or a way to find an elusive locator, then refactor.

Two features make it a system-testing tool. The `request` fixture calls the backend after the UI flow to check the registration was really saved. And `AxeBuilder` from axe-core's Playwright integration scans the page in a couple of lines; his demo app fails on insufficient colour contrast.

## Fixtures are great; don't get addicted

`test.describe` and the before/after hooks exist, but the interesting tool is fixtures, borrowed from pytest and TestNG: shared setup and teardown across files. He wraps a page object for the registration form in a fixture that also ticks the terms checkbox, so every test starts with an enabled button. "They're cool. Don't get addicted to them," he warns.

## Should you switch?

New to web automation: take a hard look at Playwright, since it has everything in the box. Already have a big Selenium or Cypress suite: write your next tests in Playwright if you like, but don't rewrite everything, because both are still moving and there will always be a newer tool. Keep using page objects, and keep codegen output out of your long-lived suite.

## Who should watch?

Developers who want end-to-end tests next to their unit tests, and testers comparing frameworks. It is a solid one-hour onboarding.

## Related Conf42 talks

- Taslan A. Graham on [accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.
- Gil Zilberfeld on [refactoring patterns for APIs](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns) at Conf42 JavaScript 2023.
- Sharon Barr on [GenAI dev tools for unit testing](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation) at Conf42 JavaScript 2024.

[Watch Gil Zilberfeld's talk](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing)

[Watch the talk on YouTube](https://youtu.be/xSNAITlEuXw).

## Watch the talk

[Playwright In An Hour](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
