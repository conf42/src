# Six questions to ask your code before someone else has to read it

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/six-questions-for-collaborative-code

In short: Chris Miller and Liz Kaufman (School Of Code) at Conf42 JavaScript 2022 on six questions that make code readable by juniors, teammates and non-developers.

Most clean-code advice is written for the author. At Conf42 JavaScript 2022, Chris Miller (Internal Services Lead) and Liz Kaufman (Lead Coach and Head of Bootcamps), both of School Of Code, turn it around: the test of your code is whether someone else - a junior, a teammate, a product owner, or you in six months - can pick it up. They frame it as six questions, talked through as a conversation between a developer of 22 years and a coach who has taught over 300 bootcampers.

The questions: is your plan extensive enough to help someone else, is your code abstracted enough to minimise (mental) load, encapsulated enough to be clear, tested enough to be confident, documented enough to help, and clear enough that a non-developer can understand it. Chris put the last one at the end on purpose because it is the scary one.

## Why plan before you type?

Liz's argument is simple: for anyone new to code, the logic is hard and the syntax is hard, so doing both at once is a recipe for trouble. Break the logic down until it won't break down any further, then layer the code on top.

They demo it live on a calculator that handles whole numbers only and does add, subtract, multiply and divide. Walking the plan step by step finds the pitfall before any code exists: three divided by two. Now you have a decision to make (round up, round down, or switch to floats) and, as Liz points out, an early, honest conversation with whoever wrote the brief. Pitfalls in the plan are cheaper than pitfalls in production.

Chris adds a rule worth stealing: if your plan uses words the team won't know (his example is a PHP trait attached to an abstract class), put the definitions or a docs link right in the plan. A senior forgets what a junior doesn't know, and a junior sometimes has the idea the senior missed.

## How much abstraction is enough?

Chris defines abstraction as showing what's needed now and hiding what isn't. Liz describes the moment bootcampers learning Express move from one big app.js to separate routers and models: everyone panics, then a few hundred lines later everyone gets it. Her caveat is the useful part: hidden must not mean lost. Name the function for what it does and keep a folder structure that leaves breadcrumbs, so going under the hood is not a black box.

On naming, Chris notes the code doesn't care - you could call your users fish. Liz makes the same point in class by renaming a variable potato and running it anyway. Names are for people, so pick them with people.

Encapsulation gets the OOP and functional view side by side. Chris offers a checklist from OOP that still works if you swap class for file: all related things easy to identify, unrelated things easy to tell apart, and "no data should be accessible that's not needed" - the user's password never travels to the front end. Liz's functional take: a methods file shouldn't know it lives in a router. When one of their database providers went down, only the connection string had to change, which they recognise as dependency inversion explained in plain words.

## Tests for confidence, not for coverage

Liz pushes back on the school of thought that every second of code needs five seconds of tests: everything is a trade-off, including testing. The goal is confidence that the user gets what they need and that a teammate can add a feature without breaking your work from two days ago. They lean on Kent C. Dodds' line about tests resembling how the software is used, and on the QA-engineer-walks-into-a-bar joke, where every edge case is covered and the bar burns down when a customer asks for the bathroom. Chris's practical fix: put unfinished work in front of a user as early as possible, so the final user acceptance test is short.

## Documentation that answers why

The sweet spot sits between commenting every `1 + 1` and writing nothing. Chris's rule: docs tell you how to get set up and what the code does; comments are for the why. His example is a value converted from integer to string to float, which looks daft until a comment explains that the calculation, the front end and the database each needed a different type. Liz wants verb-tense function names (greet, calculate, add) and then parameters that finish the job - not `add(x, y)` but first number and second number.

## Who should watch

Juniors, bootcamp grads, and the seniors who pair with them. It is a conversation, not a code-heavy talk, and the hit-by-a-bus question at the end is the one to take to your next retro. As Chris Miller said at Conf42 JavaScript 2022, "If you were hit by a bus tomorrow, could anybody else pick up your work?"

## Related Conf42 talks

- Karan Balkar on [clean code](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code) at Conf42 JavaScript 2021.
- Victor Rentea on [code review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) at Conf42 Enterprise Software 2021.
- Marcell Endrey on [teaching JavaScript to the uninterested](https://www.conf42.com/JavaScript_2022_Marcell_Endrey_teaching_the_uninterested), from the same event.

[Watch Chris Miller and Liz Kaufman's talk](https://www.conf42.com/JavaScript_2022_Chris_Miller_Liz_Kaufman_clean_concise_collaborative_code)

[Watch the talk on YouTube](https://youtu.be/MhiilrjyCwM).

## Watch the talk

[Clean, Concise, Collaborative Code](https://www.conf42.com/JavaScript_2022_Chris_Miller_Liz_Kaufman_clean_concise_collaborative_code) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
