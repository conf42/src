# Cypress tests that survive a refactor, and a few that run in production

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/cypress-tests-that-survive-refactoring

In short: Rob Richardson (Shoreline.io) at Conf42 JavaScript 2022 on Cypress end-to-end tests, custom commands, fixtures and data-cy selectors

The point of end-to-end tests is to let you refactor mercilessly without spending the following week cleaning up regressions. At Conf42 JavaScript 2022, Rob Richardson, Developer Advocate at Shoreline.io (and a former Gulp contributor), walks through Cypress from `npm install` to a TypeScript test suite against TodoMVC and a Hacker News PWA, then lands on the practices that keep such a suite from becoming its own fragile tower.

It's a hands-on intro aimed at people who haven't written a Cypress test yet, and his slides and code are on robrich.org.

## Why Cypress rather than Selenium?

He places end-to-end tests among the other kinds (function, component, service, API), each with its own tools, and then compares the end-to-end options fairly:

- **Selenium** invented the category and uses WebDriver, which has all but become a web standard. But it moves the mouse and waits, so slow APIs lead to longer timeouts or reruns: slow and brittle.
- **Cypress** runs a browser plugin that watches the DOM and continues as soon as it settles. The trade-off is the browser list it chose to support: Chrome, Firefox, Edge and its built-in Electron, but not Safari or IE. The API feels like jQuery, which he admits is a little dated.
- **TestCafe** uses CSS selectors and feels native, but you shim data between a browser context and a test context.
- **Playwright** builds on the Puppeteer approach and supports lots of languages, though its assertion style feels odd if you grew up on Mocha and Chai.

Cypress is built on Mocha and Chai, so anyone who knows Mocha, Jest or Jasmine will feel at home.

## What does a first suite look like?

`npm install cypress`, then `npx cypress open` starts the runner and can scaffold example tests. Tests run in a clean browser instance with no cookies or plugins from your daily profile. You click through each step, see where it clicked, open DevTools and set breakpoints, and read the console output for each step.

His TodoMVC suite (the AngularJS implementation, though you can swap frameworks) shows the idioms: `beforeEach` visits the page, the first test checks the URL (which caught the site moving from HTTP to HTTPS while he was writing the talk), then type a todo with `{enter}`, toggle it complete and assert the `completed` class, delete one. That last one needs `force: true`, because the destroy button only appears on hover and Cypress fires JavaScript events, not real mouse moves. Notice there is no `await` anywhere; Cypress queues the commands.

For TypeScript, a `tsconfig` in the Cypress folder extends the root one and adds the Cypress types. In his project (an older Cypress) `cypress.json` and a plugins file set up the folders; newer versions merge the two.

## Mock the API, then test it for real too

The Hacker News PWA is the more interesting test, because you don't know what today's stories are. `cy.intercept` with a regex answers the request with a fixture whose first story has a known title, so you can assert the component renders it. Then a second test lets the real API through and checks there are 30 stories.

"If we only mock out all of our API requests, we won't be able to validate that our site works, only that our site works if we assume the API behaves that way," Rob Richardson said at Conf42 JavaScript 2022.

## The practices worth stealing

- **Select by `data-cy` attributes**, not long XPaths that break when the markup moves. A side benefit: the attribute documents that a test depends on that element.
- **Custom commands for frequent tasks**, such as a `todo add` command with a TypeScript declaration file. It's the page-object idea from Selenium, and a refactor touches one place.
- **Log in once**, save the token and reuse it (or fetch one from a test API), instead of logging in at the start of every test. Test the login itself separately.
- **Fixtures for mock data**, such as standard users and result sets, so tests stay short and legible.
- **Run some tests in production.** A walk from the home page to the shop, the cart and almost-checkout every 15 minutes or every hour tells you the site is down before customers do.

That last point flips the usual worry about test hooks shipping to production. "So maybe having our test content in production is actually a good thing," he said.

## Who should watch

Front-end developers who rely on manual clicking before a release, and teams on Selenium wondering what they'd gain. The Cypress specifics are from 2022, so check the current config layout, but the testing advice hasn't aged.

## Related Conf42 talks

- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components), also at Conf42 JavaScript 2022.
- Gil Zilberfeld on [Playwright test automation](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024.
- Dmitry Vinnik on [web testing with Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium) at Conf42 JavaScript 2021.

[Watch Rob Richardson's talk](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests)

[Watch the talk on YouTube](https://youtu.be/J_l8g3J9sus).

## Watch the talk

[Gaining Confidence with Cypress Tests](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
