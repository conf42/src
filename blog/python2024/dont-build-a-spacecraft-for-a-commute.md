# A stats API with a few dozen requests a day doesn't need a message bus

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/dont-build-a-spacecraft-for-a-commute

In short: Alex Sharypov (Playrix) at Conf42 Python 2024 on avoiding overengineering with task refinement, small increments, tests and planned refactoring.

Most overengineered systems start with one unasked-for requirement. At Conf42 Python 2024, Alex Sharypov, Python Software Developer at Playrix, traced how a statistics endpoint worth a few days of FastAPI work turns into a weeks-long, message-bus-driven project nobody can change cheaply, and set out six habits that stop it from happening.

It's a short, process-focused talk with no code on screen, aimed at teams and tech leads more than at individual Python tricks.

## What counts as overengineering?

His definition: using more complex and advanced technologies than the task actually needs. He blames three forces. Developers like building something impressive. Managers bring tasks with an unclear scope. And there's an endless supply of fashionable architectures and algorithms, while most business problems are solved by popular frameworks and boring code that won't look good on a CV. Alex Sharypov said at Conf42 Python 2024: "As a metaphor, we could make a spacecraft to travel between two points in the same city. Cool, expensive, but useless."

## How does a few days of work become several weeks?

The worked example is a front end that needs statistics, aggregated from other services' APIs. Context matters, and here the context is modest: no high load, no response-time requirement. "There will be several dozen requests per day," he said. The sufficient solution is a FastAPI (or Django, or Flask) app that queries the sources asynchronously in real time, processes the results and returns JSON, scaling with more workers behind a gateway if it ever has to.

But nobody pinned that context down, and someone insists the API must be very fast and survive heavy traffic. Architecture invention begins: separate workers fetch from the sources over message queues, store everything in a local repository and serve from there, and the source services must change to publish on the bus. Some source teams refuse. A few days of estimated work becomes several weeks. The team falls behind, cuts corners, and moves the tests to the technical-debt pile. The code ships, sort of, and the first change request means touching several nodes of a system that never needed to exist. Everyone is satisfied except the client, who paid for it.

## Six habits that keep it simple

His fixes are mostly organisational:

1. **An experienced developer** who can judge the task and its architecture honestly.
2. **Task refinement**: analyse the business requirements and clarify every detail before design starts.
3. **Architecture review**: decide where change will happen and how the code is organised, and weigh load, processing time, correctness, validation and error handling. If the design starts collecting parts that may be useful one day, split them into later iterations.
4. **An iterative process**: break the work into increments, each one shippable to production on its own.
5. **Refactoring and optimisation**, planned rather than improvised.
6. **Tests** covering the business scenarios during development, so later refactoring can't silently break working interfaces.

## Small increments, shipped separately

His example is changing the sort field of a query, which needs a new index. Ship the index first. Then switch the code to sort by the new field. Then, if nothing else uses it, drop the old index. You could release all three at once, but in bigger cases release assembly and merge conflicts become the bottleneck, so you hide unfinished features and deliver in parts. Smaller increments are easier to review, conflict less and are less likely to hide a mistake. After each increment, get it to the consumer and collect feedback; sometimes a partial feature is enough, and sometimes the client cancels the rest.

## Refactoring is not optimisation

He is strict about the difference. Refactoring improves code without adding features: hunt the dirty spots (duplicated code, long methods, large classes, long parameter lists, redundant temporary variables, data classes, ungrouped data, leftover debug output) and simplify, without rewriting the service from scratch, which is re-engineering. Query tuning, speed, memory and leak fixes are optimisation, which matters but often makes code harder to read and creates new refactoring work. Both cost money without adding features, so tell the client upfront that development doesn't end when the service first works. In his experience, most clients accept that when they hear it before the work begins.

The last ingredient is shared ownership. Decisions should be made by the whole team, knowledge spread across it, and code documented. "When responsibility is shared among everyone, the quality will be good," he said, while a single owner tends to produce subjective, suboptimal designs.

## Related Conf42 talks

- Xe Iaso on [a blog so overengineered people think it's a static site](https://www.conf42.com/Rustlang_2022_Xe_Iaso_blog_hilariously_overengineered), the deliberate version of the problem.
- Karan Balkar on [why clean code is no longer a myth](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code).
- Gil Zilberfeld on [TDD in legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code).

[Watch Alex Sharypov's talk](https://www.conf42.com/Python_2024_Alex_Sharypov_improve_application_code_quality)

[Watch the talk on YouTube](https://youtu.be/S5FJbG5i8Vo).

## Watch the talk

[How to improve application and code quality without overengineering](https://www.conf42.com/Python_2024_Alex_Sharypov_improve_application_code_quality) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
