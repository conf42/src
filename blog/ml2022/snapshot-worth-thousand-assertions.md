# A snapshot is worth a thousand assertions

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/snapshot-worth-thousand-assertions

In short: Andrew Knight (Applitools) at Conf42 Machine Learning 2022 on visual AI testing that catches the UI bugs locator-based tests miss

Your login test passes while the logo on the login page is plainly wrong. Andrew Knight, the Automation Panda, Developer Advocate at Applitools and director of Test Automation University, uses exactly that bug at Conf42 Machine Learning 2022 to show why locator-based assertions miss visual breakage, and how visual AI snapshots replace pages of brittle checks with one line.

It is a testing talk at an ML conference, and it is a demo of his employer's product, Applitools Eyes. The argument about what assertions can and cannot see holds whatever tool you use.

## Why do functional tests miss visual bugs?

Andrew reduces all testing to one formula: interaction plus verification. Automation scripts both, which means humans still write the checks and fix them when they break.

"Paradoxically, test automation isn't fully autonomous," Andrew Knight said at Conf42 Machine Learning 2022.

His example is a four-step smoke test against the Applitools demo banking app, in Java with Selenium WebDriver and JUnit: load the login page, verify it, log in, verify the main page. Verifying the login page means waiting for five elements by locator: logo, username, password, sign-in button, remember-me checkbox. Verifying the main page is, in his word, a doozy: a regex for the banner that says your nearest branch closes in so many minutes, lists of menu items mapped and compared, transaction status pills filtered against an allowed set. And it still ignores dates, amounts and descriptions, a risk-based trade-off every tester makes.

Then he swaps in a second version of the login page with a different logo, a different sign-in button and a shifted checkbox. The test still passes, because every locator still finds its element. If it clicks, it works, and the visuals are a blind spot.

## Pixel diffs are too fragile, which is where the AI comes in

Visual testing compares a baseline snapshot with a new checkpoint. Humans have always done it by eye, and do it well, but they do not scale to CI that deploys several times a day. (He brings in the legend of John Henry, who beat the steam drill and died of exhaustion, as the cautionary tale.)

The obvious automation, a pixel-by-pixel diff, fails on its first real test. His demo is a pair of underwater octopus pictures with ten differences. Shifted a few pixels to the side, the pixel comparison flags nearly every pixel as different and finds none of the ten. Applitools' visual AI, in strict mode, pinpoints all ten and ignores the noise. That, he argues, is what makes automated visual testing usable: highlight missing elements, colour changes and skewed layouts, not padding shifts no human would notice.

## What the code looks like after

The migration is small. Add the eyes-selenium-java3 Maven dependency, set an API key as an environment variable, configure a VisualGridRunner (concurrency of 5 in his code) and a browser config (Chrome at 800 by 600), and open an Eyes object per test. Interaction methods stay. Verification methods collapse: the five waits on the login page become one window snapshot call, and the long main-page method goes the same way.

"If a picture is worth a thousand words, then a snapshot is worth a thousand assertions," Andrew Knight said at Conf42 Machine Learning 2022.

In the live run, the first execution creates baselines. The second passes. The third, with the altered login page, comes back unresolved, with the icon, the button text and the checkbox shift highlighted. He gives it a thumbs down, and the next run with the same change fails automatically.

## Cross-browser testing without rerunning the test

The last trick relies on the difference between a screenshot and a snapshot. A snapshot captures the DOM, HTML, CSS and JavaScript, so Applitools' Ultrafast Grid can re-render it on browsers you do not have locally. He adds five desktop browsers (Chrome, Firefox, IE 11, Edge, Safari) and five emulated mobile devices, runs the test once locally on Chrome, and all ten checks finish in 46 seconds, against several minutes for ten conventional UI runs.

His closing point is about adoption: teams think visual testing is for mature automation shops, and he argues the opposite. Start with a smoke test that visits pages and snapshots them, which he calls 80% of the value for 20% of the work, then add traditional assertions later. Visual testing does not replace functional testing; it makes it stronger.

## Who should watch

Test automation engineers drowning in locator maintenance, and front-end teams who keep shipping CSS regressions that green builds never caught. The code is Java, but the pattern carries to any language.

## Related Conf42 talks

- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.
- Dmitry Vinnik on [web testing with Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium) at Conf42 JavaScript 2021.
- Rob Richardson on [confidence with Cypress tests](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests) at Conf42 JavaScript 2022.

[Watch Andrew Knight's talk](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing)

[Watch the talk on YouTube](https://youtu.be/GpFtkqdto8g).

## Watch the talk

[How Visual AI Makes Testing a Breeze](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
