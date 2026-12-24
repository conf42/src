# Only tests left? Write them first, and let bowling prove it

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/tdd-bowling-kata-business-flows

In short: Tal Doron (NICE) at Conf42 JavaScript 2021 on why developers dislike tests and how TDD with business-flow tests fixes it, live-coding the bowling kata in Jest

If you have ever said "I've finished, it's working.. only tests left" at a stand-up, Tal Doron, Principal Software Engineer at NICE, would like a word. In his Conf42 JavaScript 2021 talk, [I've finished, it's working... only tests left..!?](https://www.conf42.com/JavaScript_2021_Tal_Doron_only_tests_left), he explains why so many developers dislike writing tests, then live-codes Uncle Bob's bowling kata in Jest to show the alternative: tests first, written against business flows rather than code structure, so that when the code works the task really is done.

Doron spent years as a backend developer before becoming a technical coach, running an agile software engineering training across NICE's R&D teams and then pairing with those teams on their own backlog. The talk feels like a condensed version of that class.

## Where is the love?

He surveyed several hundred developers before the talk. About 45% said they like writing tests, 50% said they don't but see the value, and about 5% hate it. He suspects the sample is biased towards people who care about testing, and still concludes that roughly 55% of developers do not like something they spend a lot of their time doing, which is how it ends up done badly.

He blames two effects:

- **The afterthought effect.** Tests written after the code mean reworking code you already know works, and treating test code as a second-class citizen with no design principles. Under deadline pressure, there is no time to test, which causes defects, which causes more stress, and an incomplete suite that nobody trusts.
- **The unit effect.** Read the test pyramid as an order to test the smallest units in isolation and you get piles of mock objects, a massive number of tests, and refactoring hell: nobody refactors when it means rewriting three or four hundred tests. Units pass, integration breaks, trust drops again.

## Kent Beck's two rules, plus three

The fix is Kent Beck's TDD: write new code only when an automated test has failed, and eliminate duplication by refactoring before you continue. Red, green, refactor, with design thinking saved for the refactor step. Doron adds three guidelines that carry most of the weight:

- A unit is a business flow, and tests should not know the structure of the code.
- Mock objects are only for external boundaries: databases, I/O, streams, other services. Never an internal layer.
- Test code is as important as production code, and gets the same clean-code treatment.

## The bowling kata, test by test

The kata (code katas being Dave Thomas's idea, this one from Bob Martin) asks for two methods, roll(pins) and score(), for a ten-frame game with spares, strikes and a possible third roll in the last frame. Doron starts from the simplest flow, a gutter game scoring zero, and makes it pass by returning 0. A game of all ones forces a running total. A third test exposes that a module-level score is shared between players, so he refactors to a class with a beforeEach, then removes duplication in the tests too.

Spares force the switch from iterating over rolls to iterating over frames, and he replaces a comment with an extracted, well-named method, his rule being that comments are only for what readable code cannot say. Strikes follow, the loop index becomes frame, and then he adds a perfect game expecting 300. It passes without any code change: the implementation is already complete.

Should he keep adding tests? Doron said at Conf42 JavaScript 2021: "So I want my test suite to be small but very powerful." Every test is code you maintain; an edge case like the perfect game earns its place, a pile of redundant ones does not. As for the if/else chain that the open-closed principle frowns on, he is relaxed: the rules of bowling are a closed set.

## Who should watch

Developers who write tests last and resent it, and teams whose unit suites make refactoring scary. If you have never watched someone do TDD for real, the live kata is the main event. His closing advice: go for business flows over unit tests, stop mocking everything, and practise on katas until test-first is muscle memory.

## Related Conf42 talks

- Dmitry Vinnik on [modern web testing beyond Selenium](https://www.conf42.com/JavaScript_2021_Dmitry_Vinnik_Web_Testing_Selenium), from the same event.
- Nahuel Garbezza on [Testy, a minimal testing tool designed for teaching](https://www.conf42.com/JavaScript_2021_Nahuel_Garbezza_Testy_testing_tool_teaching), also at Conf42 JavaScript 2021.
- Karan Balkar's [Clean code is no longer a myth](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code), Conf42 JavaScript 2021.

[Watch Tal Doron's talk](https://www.conf42.com/JavaScript_2021_Tal_Doron_only_tests_left)

[Watch the talk on YouTube](https://youtu.be/bmZGbXNftGg).

## Watch the talk

[I've finished, it's working... only tests left..!?](https://www.conf42.com/JavaScript_2021_Tal_Doron_only_tests_left) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
