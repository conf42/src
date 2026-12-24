# The best code review ends with the reviewer reverting his own fixes

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/code-review-tea-and-revert

In short: Victor Rentea at Conf42 Enterprise Software 2021 on code reviews that teach, aiming to understand the code rather than hunt bugs

The best code review Victor Rentea ever saw ended with the reviewer throwing away every change he had just typed. At Conf42 Enterprise Software 2021, Victor, a Java Champion, independent technical trainer and founder of the Bucharest Software Craftsmanship Community, argues that a review exists to understand code and teach people, and that finding bugs is a side effect.

It's a short talk about behaviour, not tooling, and it gives you things you can try in your next review.

## What did the perfect review look like?

Victor tells the story of an old friend, a developer with more than 15 years of experience. When he called you for a review, you got the comfortable armchair while he took the bad chair, a cup of tea, maybe some chocolate. He had already read the code. He suggested small improvements and typed them in front of you. When you disagreed after he'd explained his reasoning, he let it go.

After 15 to 30 minutes of small refactorings, the bigger refactoring you had half-seen hours earlier became obvious. And just as you begged him to commit, he reverted everything and told you to do it yourself. You left with the big picture and the energy to rebuild it, missing a few small steps but owning the result.

Victor's reading: when a review is too complex for line comments, the reviewer turns it into an ad hoc pair programming session. Remotely, that means switching your camera on. Reviewing someone's code while they stare at your profile photo of a dog isn't fair. Faces let you soften a point, show hesitation and see how it lands.

## Is the reviewer looking for bugs?

No, Victor says. The reviewer's job is to understand the solution. A review is a readability test: can someone else follow this code? Bugs turn up along the way. The author should also come away having learned something.

When the same topics keep coming up, don't repeat yourself in every review. Take a distilled code sample to a team design meeting, 30 minutes to an hour every two weeks, or a brown-bag session, and debate it there with other teams too.

## The reviewer is already annoyed

The most honest part is about the reviewer's state of mind. You are reverse-engineering someone else's train of thought, which puts you in a passive-aggressive stance before you start. "You are by definition frustrated," as Victor said at Conf42 Enterprise Software 2021. So when you find something awful, comparing Strings or boxed Longs with ==, don't explode. Give the author a second chance to find it. With someone new or inexperienced, switch to a more guided, teaching style.

And never confuse opinion with fact. Focus on what really hurts maintainability or causes bugs, not on coding guidelines that don't matter.

## Tips for the author

- Work on it until you'd be proud to put it on your CV.
- Run Sonar before committing so the trivial issues never reach a human.
- For complex work, ask a senior for an in-flight review on your feature branch.
- Make micro-commits, and commit large automated refactorings (an IntelliJ package rename touching thousands of classes) separately from manual edits, so the reviewer looks at the lines where you used your brain.
- Sketch a supporting diagram, on a collaborative whiteboard or as text-based UML.

His closing advice includes tolerating imperfect code. His friend would accept less from a junior than from a senior, because "it's more important to keep a team straight than to have the best coding style." And pair programming still beats any review, because learning goes both ways.

## Who should watch

Team leads and seniors who do a lot of reviewing, and anyone whose reviews have started to feel like a fight. Fifteen minutes with a story you'll want to copy.

## Related Conf42 talks

- Israel Heringer on [efficient code reviews](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase) at Conf42 DevOps 2024.
- German Urikh's [code review tips](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_German_Urikh_code_review_tips) at Conf42 SRE 2024.
- Yehonathan Sharvit on [data-oriented programming in Java](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming), from the same event.

[Watch Victor Rentea's talk](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review)

[Watch the talk on YouTube](https://youtu.be/62rNT-bo1G0).

## Watch the talk

[The Perfect Code Review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
