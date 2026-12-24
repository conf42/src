# Unit tests that read like sentences, built from a doorknob

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/unit-tests-that-read-like-sentences

In short: Joe Skeen (World-Class Engineers) at Conf42 Rustlang 2023 on four keys to unit testing, from use-case sentences to nested Rust test modules and macros

Most developers agree unit tests matter and quietly dread writing them. At Conf42 Rustlang 2023, Joe Skeen, Developer and Mentor at World-Class Engineers, argues the dread is a skills gap, not a character flaw, and fixes it with a bathroom doorknob: write the behaviour as plain sentences first, then turn each sentence into a Rust test whose name reads back as that sentence.

Joe has been writing code for nearly 30 years, and his diagnosis is blunt. As he said at Conf42 Rustlang 2023: "I've come to the conclusion that most developers are uncomfortable with unit testing simply because they never learned how to do it well." Self-taught developers never hear the term, CS courses mention it without making it stick, and bootcamps leave it off the critical path to a first job. Add a management edict demanding a coverage number and you get people who associate tests with punishment.

## Key 1: break it down into sentences

His running example is a privacy doorknob, the kind with a push button on the inside. Before any code, he names the parts (inside knob, outside knob, push button, latch bolt; the latch plate belongs to the door frame, so it's outside the unit) and starts writing behaviour:

A privacy doorknob, when the push button is not pressed, when the user turns the inside knob, should also turn the outside knob.

Each sentence immediately suggests the next one. Should it retract the latch bolt? Does direction matter? Clockwise on the inside means counterclockwise on the outside. Then the pressed state: the outside knob shouldn't turn at all, while turning the inside knob pops the button out. Then the odd cases: a pin in the outside hole, closing the door on a locked knob, a user applying excessive force. Those last ones are a conversation for the business analyst, which is the point. Given/when/then works too if you prefer BDD phrasing.

It also makes his case for unit tests over end-to-end ones: try listing every permutation for the whole door and the pile becomes unmanageable, while each component can be specified on its own.

## Key 2 and 3: treat test code like production code, and ignore the coverage number

The flat list of sentences is already unreadable, so he nests it: doorknob, then button state, then action, then expected outcomes. Duplication in tests deserves the same DRY instinct as anywhere else.

And coverage isn't the goal. Start from use cases, he says, and you end up close to 100% coverage as a side effect. As he put it at Conf42 Rustlang 2023: "You're not testing to get a certain percentage of code coverage."

## Key 4: arrange, act, assert, then let Rust do the boilerplate

The Rust part is where the talk earns its place at a Rust conference. The nested sentences map directly onto nested `mod` blocks inside `#[cfg(test)] mod tests`, with the last clause as the test function name. The test runner output then reads as the original sentence, something like `when_the_push_button_is_pressed::when_the_user_tries_to_turn_the_outside_knob_clockwise::should_not_retract_the_latch_bolt`. A failing test tells you which requirement broke, in words a non-technical person can follow.

From there he refactors step by step:

1. Each test does arrange, act and assert inline.
2. An `action()` function moves into the module whose name describes that action, so renaming `turn_outside_knob` touches one place.
3. An `arrange()` function moves up to the module that describes the state, here the pressed push button.
4. A `macro_rules! it` macro takes the test name, arrange and action functions, and finally an assertion closure, so every test is one line.

Once that structure exists, he says, AI code completion becomes useful; starting from scratch with AI-written tests disappointed him. His claim on speed: "once you get some momentum, you can pump out over 100 top quality unit tests in under an hour."

## Can you overdo it?

Yes, and he says so. For a function that strips vowels, test classes of input, not every string: empty, some vowels, only vowels, no vowels, very long, and Unicode such as emoji. Ten tests or a hundred is fine, as long as each one is there for a reason.

He admits he's still new to Rust and that the knob implementation could be more idiomatic. That doesn't matter much; the testing approach transfers to any language, and the nested-module trick is a cheap way to get RSpec-style readable test names out of plain `cargo test`.

## Who should watch

Anyone who writes tests because the pipeline makes them, and team leads looking for a way to teach it. Mocking, async and multithreaded testing are out of scope; he leaves those for another talk.

## Related Conf42 talks

- Gil Zilberfeld on [TDD in legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.
- Mohammad Quanit on [test-driven development in Go](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development) at Conf42 Golang 2023.
- Ivan Pesenti on [building a complex app with TDD](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd) at Conf42 Golang 2023.

[Watch Joe Skeen's talk](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing)

[Watch the talk on YouTube](https://youtu.be/-fDIPnG6xJc).

## Watch the talk

[Fall in LOVE with Unit Testing!](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
