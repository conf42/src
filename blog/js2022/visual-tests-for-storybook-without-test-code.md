# Visual tests for every Storybook story, zero new test code

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/visual-tests-for-storybook-without-test-code

In short: Andrew Knight (Applitools) at Conf42 JavaScript 2022 on visually testing Storybook components across 10 browser configs with Applitools Eyes.

A button that quietly goes from round to rectangular passes every functional test you have. At Conf42 JavaScript 2022, Andrew Knight, developer advocate at Applitools and better known as the Automation Panda, shows how to catch that class of bug by visually testing every story in a Storybook component library across browsers, without writing a single new test case. It's a vendor demo: the tool is Applitools Eyes and its Storybook SDK, and the talk is a clean end-to-end walkthrough of it.

## Why components need eyes, not just asserts

Andrew draws the line between a web element (one HTML tag) and a component (a unit of UI made of elements, from a styled button up to a header or sidebar). Component libraries exist so a round blue button is defined once and reused everywhere. The flip side: break the component and you break every page that uses it.

Some regressions are loud, like a CSS typo that makes the button enormous. Others aren't: a colour shift, a changed corner radius. Clicking through the Storybook viewer by hand catches some of them, but it doesn't scale with a big library, and doing it again in every browser is a grind. The fix he proposes is snapshot comparison: a known-good baseline next to the latest checkpoint, with the differences highlighted.

## How much setup does it take?

Very little, which is the point of the talk:

- `npm install` the Applitools Eyes Storybook package. It works for any project with a Storybook library - React, Angular or Vue.
- Add an `applitools.config.js` with a concurrency setting (free accounts get one) and a batch name for the dashboard.
- Set the `APPLITOOLS_API_KEY` environment variable from a free account.
- Run `npx eyes-storybook`, pointing it at the static files directory with the `-s` option.

The SDK starts Storybook, finds every story and tests each one. His demo library has four components (button, header, scroll button, text input) but nine stories, because the button alone has five variants. As Andrew Knight said at Conf42 JavaScript 2022, "you won't even need to write a single line of new test code."

## Baseline, checkpoint, thumbs up or down

The first run marks all nine as new: those are the baselines. The second run, with no changes, marks all nine passed. Then he turns the primary button flaming red. Seven pass, two are unresolved: the button story and the header, where Eyes narrows the difference down to the sign-up button. Unresolved means a human decides. Thumbs up makes the checkpoint the new baseline; thumbs down keeps the old one and records a failure.

The second experiment is sneakier. He changes the header title and deletes the `justify-content` rule from the header wrapper, so the buttons slide from the right edge to sit beside the title. Match levels help sort out what kind of change that is. Strict looks for anything a human eye would notice. Content focuses on text and colour. Layout ignores the text and highlights only what moved - here, the buttons. He cares about both, stays on strict, and gives both header stories a thumbs down as a real visual bug.

## 90 snapshots in 37 seconds

Everything so far ran in Chrome. Adding a browser list to the config - five desktop browsers with viewport sizes and five mobile devices, each with a set screen orientation - turns nine stories into 90 tests. On the Applitools Ultrafast Grid the whole batch took 37 seconds, against what he estimates could be several minutes to an hour for traditional cross-browser runs. Testing big components with responsive layouts in isolation means a broken breakpoint shows up before it spreads to every page.

## Where does it fit in the pipeline?

Andrew puts visual component tests between integration and end-to-end tests, since components are UI units. Run them in CI. His example repository has a GitHub Actions workflow on Ubuntu that checks out the code, sets up Node.js, installs dependencies and runs the same command, triggered when a pull request opens; the API key is the only input it needs.

## Who should watch

Frontend teams with a Storybook library and no visual regression coverage, and anyone weighing a visual testing tool. It's a product demo, so treat it as one, but the baseline-checkpoint workflow and the strict-content-layout distinction apply to any visual testing setup.

## Related Conf42 talks

- Andrew Knight on [visual AI testing](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing) at Conf42 Machine Learning 2022.
- Milecia McGregor on [Storybook with Redwood](https://www.conf42.com/JavaScript_2021_Milecia_McGregor_Storybook_Redwood) at Conf42 JavaScript 2021.
- Rob Richardson on [confidence through Cypress tests](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests), from the same event.

[Watch Andrew Knight's talk](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components)

[Watch the talk on YouTube](https://youtu.be/GO9GXUzokkk).

## Watch the talk

[Visually Testing Your Components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
