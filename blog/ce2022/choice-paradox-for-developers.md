# Call it payment_avocado and keep coding, on the choice paradox

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/choice-paradox-for-developers

In short: Fabricio Buzeto (bxblue) at Conf42 Chaos Engineering 2022 on beating developer choice paralysis by storing, delaying and modelling decisions

Pick PayPal and you now have to pick a queue; pick Kafka and you now have to pick a language. At Conf42 Chaos Engineering 2022, [Fabricio Buzeto](https://www.conf42.com/Chaos_Engineering_2022_Fabricio_Buzeto_learning_to_overcome_the_choice_paradox), CTO at bxblue, argues that every engineering decision spawns more of them, and that the cure for freezing up is less about willpower and more about giving your brain somewhere safe to park what it's worried about.

It is a human-side talk with code examples, built on Barry Schwartz's The Paradox of Choice and David Rock's Your Brain at Work. No chaos experiments here, unless you count your own head.

## Why do more options make it worse?

He walks through Schwartz's main points. We tie freedom of choice to well-being, yet more choice doesn't seem to make us better off. Buyer's remorse drives a lot of it: we stall because we want to avoid regretting the pick. His example is painting a house grey when there are endless greys; an architect's short palette makes the decision possible.

Too many options lead to analysis paralysis, where fear of a mistake outweighs the value of deciding on time. Freedom feels like the opposite of commitment, so committing feels like a loss. Rules aren't a lack of choice: early Twitter's 140-character limit, in his telling, fed creativity rather than killing it. And then there's fear of missing out on the option you didn't consider.

## What is your brain doing meanwhile?

He is upfront that he isn't a neuroscientist, then gives a working model with two parts. The prefrontal cortex does reasoning: energy hungry, synchronous and low on working memory, so it copes by chunking big ideas into small ones (Brasília is in Brazil, which is in South America). The hippocampus stores memories and connects them asynchronously, which is why the forgotten milk surfaces in the middle of your flow state and breaks it.

His prescription is to make both feel safe. Store information outside your head somewhere you trust. Review and re-evaluate those notes, and write them so you understand them later. And delay decisions, which only calms the brain if the delayed decision is written down and reviewed.

## What does that look like in code?

Three examples, all on a loan-evaluation method. First, naming: he can't think of a good name for a payment amount, so he picks a silly one on purpose.

Fabricio Buzeto said at Conf42 Chaos Engineering 2022: "So I'll just make a mark here, I'll just call payment avocado."

It will never survive code review, not even his own, so it works as a reminder. He finishes the feature and comes back to rename it installment_monthly_value, which says both the period and the loan context. He pairs this with the Pomodoro technique: 25 minutes on, 5 off, a 15-minute break after four, with review and replanning built in.

Second, a refactor: when new behaviour has to land in code you don't trust, isolate the old code behind an old_evaluate method, add the new path, and only then decide what the structure should be. In his case it ended up as evaluator objects mapped to scores.

Third, slicing a task: two new steps (request documents, process information) between cart and payment. Top down, bottom up or vertical slice depends on context, for example shipping document collection first so the anti-fraud team can process documents by hand while the automation is built. No clear answer, which is the point.

## How do you actually choose?

Chunk the problem, ask people who have been there, then weigh options with a method: pros and cons, AHP, conjoint or cost-benefit analysis. He considers most methods variants of the analytic hierarchy process and shows a payment-gateway matrix scored on team familiarity, coverage and pricing, with totals of 8, 7, 7 and 5. The best part, he says, is writing the criteria, because that is where you model the problem. The ranking is a starting point for negotiation; a contact at Stripe might change the pricing score.

His closing advice is to look for help, try different methods, and stop overthinking.

Fabricio Buzeto said at Conf42 Chaos Engineering 2022: "If you're overthinking, you are not choosing."

A choice can be an experiment, and you can come back and make a different one.

## Who should watch

Developers and tech leads who lose afternoons to small decisions, and managers who want a vocabulary for decision fatigue on their team. It is light on research depth and heavy on habits you can try the next morning.

## Related Conf42 talks

- Leon Adato on [poor tech choices](https://www.conf42.com/DevOps_2024_Leon_Adato_poor_tech_choices) at Conf42 DevOps 2024.
- Giulio Vian on [technical debt as the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022.
- Sylvain Kalache on [burnout in on-call SRE](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.

[Watch the talk on YouTube](https://youtu.be/WB9PH6P-FV0).

## Watch the talk

[Learning to overcome the choice paradox](https://www.conf42.com/Chaos_Engineering_2022_Fabricio_Buzeto_learning_to_overcome_the_choice_paradox) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
