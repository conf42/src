# Stop writing web tests in your backend's language

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/test-in-javascript-not-your-backend-language

In short: Dmitry Vinnik (Facebook) at Conf42 JavaScript 2021 on user-centric web testing in JavaScript, from Jasmine and Jest to WebDriverJS, Protractor, TestCafe and Cypress

A Java backend does not mean your web tests should be in Java. Dmitry Vinnik, Developer Advocate on Facebook's open source team, made that his starting point at Conf42 JavaScript 2021 in [Modern Web Testing: Going Beyond Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium): test web apps the way users see them, in JavaScript at every level of the pyramid, and pick your end-to-end framework for the app you will have in two years, not just the one you have today.

## The pyramid you draw versus the one you have

Everyone knows the test pyramid: lots of cheap, fast unit tests with low confidence, fewer integration tests, and a handful of slow, expensive end-to-end tests that give the most confidence. Vinnik points out that most teams actually run one of its anti-patterns:

- **Ice cream cone**: few unit tests, more integration tests, a big end-to-end suite and manual testing piled on top. He has worked at companies where this was the reality.
- **Hourglass**: lots of unit and UI tests, very few service tests.
- **Cupcake**: an inverted pyramid with a massive layer of manual testing.

The way out, he says, starts with deciding what you are actually testing. His running example is the classic to-do app.

## Why JavaScript, even with a Java backend?

Matching the test language to the backend is the mistake he wants gone. The user experiences the frontend, so tests should speak about what the user sees. He ties this to three ideas: a hybrid model where developers test and testers develop instead of throwing code over a wall, the ubiquitous language of domain-driven design (if the user says account, the test should say account too), and user-centric testing.

In practice that means JavaScript throughout. Unit tests in Jasmine check a single function, such as one that creates a to-do item, without caring which services sit behind it. Integration tests use Jest snapshot testing: render a React component to JSON, save it, and catch any change to its structure, class names or styles.

## End-to-end: tasks, not keystrokes

At the top of the pyramid the focus moves from developers to users. Describe tasks (user enters a username, user presses OK) rather than interactions like sending keys to a field, and use the screenplay pattern rather than page objects when you structure test code.

He then walks the tool ladder:

- **WebDriverJS**, the official Selenium bindings for JavaScript: still the de facto standard, generic and well integrated, with ID, CSS and XPath locators. The old promise manager is gone in favour of async/await. Generic is also its limit.
- **Protractor**, from the Angular team: everything WebDriverJS has, plus Angular-specific locators and knowing exactly when the app is ready, so no explicit waits. Point it at React and you end up switching off the synchronisation it was built around.
- **TestCafe** and **Cypress**: both handle waits well, run tests in parallel, give fast feedback and support recording. TestCafe's recorder is a good way to move manual testers into automation; Cypress, he notes, was getting more traction online.

## How do you choose without regretting it?

The patterns that matter are waits, parallel execution, rapid test development and recording or IDE support. Then come his rules. Vinnik said at Conf42 JavaScript 2021: "Don't try to fit a thing into a use case that doesn't work." Avoid mixing several test tools in one infrastructure, which makes a complex system at least twice as hard to test. Look at GitHub stars, npm downloads and integrations, but run a proof of concept before migrating. Think about cost of transition (betting on Protractor is risky if the company may move to React), count the hours spent maintaining Selenium tests before deciding a move to Cypress is worth it, and be honest about team skills: for a team of non-JavaScript developers, the whole JavaScript argument may not be worth the trouble.

## Who should watch

Teams with a Selenium suite and a nagging feeling they should move, and QA engineers in hybrid teams choosing between Cypress and TestCafe. Note it was recorded when Protractor was still maintained; the selection advice outlives the tool list.

## Related Conf42 talks

- Rob Richardson on [gaining confidence with Cypress tests](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests) at Conf42 JavaScript 2022.
- Andrew Knight on [visually testing your components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.
- Tal Doron on [testing when the code already works](https://www.conf42.com/JavaScript_2021_Tal_Doron_only_tests_left), from the same event.

[Watch Dmitry Vinnik's talk](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium)

[Watch the talk on YouTube](https://youtu.be/lVYO1_IEpxI).

## Watch the talk

[Modern Web Testing: Going Beyond Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
