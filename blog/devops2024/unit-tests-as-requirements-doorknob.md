# Your unit tests are a requirements document, so don't let AI write them

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/unit-tests-as-requirements-doorknob

In short: Joe Skeen (World-Class Engineers) at Conf42 DevOps 2024 on intuitive unit testing in PowerShell and Pester, from plain sentences to one-line asserts

Most developers agree unit tests matter and quietly hate writing them. At Conf42 DevOps 2024, Joe Skeen, Owner and Mentor at World-Class Engineers, argues the hate comes from writing them backwards, and walks through a pattern he calls intuitive unit testing: write the requirements as plain sentences first, turn the sentences into nested test blocks, and push all setup into before-each hooks until every test is a single assertion.

His examples are in PowerShell and Pester because it is a DevOps conference, but the principles carry to any language and framework.

## What is a unit test actually for?

Skeen starts with the testing pyramid and a point that is easy to forget: the higher you go, the more tests you need to cover every combination of use cases. End-to-end tests have to walk through every permutation of every feature; unit tests isolate each component, mock its dependencies and cover the edge cases with far less code. So unit tests should be the base of the strategy, and end-to-end tests used to dodge them are a problem.

His own definition does the heavy lifting for the rest of the talk. As Joe Skeen said at Conf42 DevOps 2024, "unit testing is the process of aligning requirements with reality." Done his way, a test suite reads like a list of requirements you can take to a non-technical stakeholder and ask: is this what you meant?

## Why not let ChatGPT write them?

This is where the AI argument comes in, and it is sharper than the usual hand-wringing. To get good code out of ChatGPT or GitHub Copilot you have to describe the requirements precisely. "Well, if you take all of the time to do that, you have already done about 90% of unit testing." The thinking is the job; the typing is the cheap part.

He is happy to let AI turn the sentences into test scaffolding, as long as it never touches the sentences themselves. His second reason is the training data: most unit tests in the wild are duplicated, badly named, called something like test one, and that is what the models learned from. Until that changes, he would not trust them to produce a maintainable suite.

## A privacy doorknob, specified

To separate the method from any particular codebase, he specifies something everyone has used: a privacy doorknob with an outside knob, an inside knob, a push button and a latch bolt. The requirements are sentences of the form what, when, should. A privacy doorknob, when the push button is not pressed and the user turns the inside knob clockwise, should turn the outside knob counterclockwise and should retract the latch bolt.

The list grows fast: both directions, both knobs, the locked state, what happens when someone closes an open door that is locked and the latch bolt meets the frame, and what happens if someone simply applies too much force. He does not insist every exceptional case has a graceful answer. It is fine to decide the knob breaks, as long as you know that is the decision. When the list gets overwhelming, apply DRY to the sentences: hoist the shared when clauses, and accept that some outcomes repeat.

## From sentences to Pester, one assert per test

The sentences map directly onto Pester's describe, context and it blocks, nested as deep as the conditions go, with the it statements as the leaves of the requirements tree. Each test starts out as a standard arrange, act, assert: source the file, create the doorknob, press the button, turn the outside knob clockwise, check the result.

Then the refactor that gives the pattern its name. Every describe and context gets a before-each that sets up exactly what its own sentence claims, so the arrange steps move up the tree. The action becomes a script block defined where the action is named and invoked in the innermost context. Tests shrink from roughly eight to twelve lines to a single assertion each. He also names the variables in testing vocabulary, a subject under test and an action, with a useful sanity check: if your action does not call anything on the subject under test, you may be testing your own mocks.

Run Pester with detailed verbosity, which he wishes were the default, and the output prints the original sentences back, each one ticked off.

## How many tests is enough?

His closing example is a remove-vowels function. Test classes of input, not every input: empty, null and whitespace-only strings, a short string with some vowels, only vowels, no vowels, a very long string for performance, and Unicode such as emoji or other scripts. Every combination of letters is neither feasible nor useful.

## Who should watch

Developers who write tests out of obligation, and team leads looking for a test style that juniors can follow and stakeholders can read. If your team already writes BDD-style specs with one assert per test, the PowerShell scoping tips are the new part.

## Related Conf42 talks

- Joe Skeen gave a version of this talk, [Falling in love with unit testing](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing), at Conf42 Rustlang 2023.
- Gil Zilberfeld on [TDD with legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.
- Ivan Pesenti on [TDD for a complex app](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd) at Conf42 Golang 2023.

[Watch Joe Skeen's talk](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing)

[Watch the talk on YouTube](https://youtu.be/Yx1iL8NBpJM).

## Watch the talk

[Falling in love with Unit Testing!](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
