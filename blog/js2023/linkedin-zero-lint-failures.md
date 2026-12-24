# How LinkedIn burned down 6,000 lint failures, and why the last 20% took a year

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/linkedin-zero-lint-failures

In short: Chris Ng (LinkedIn) at Conf42 JavaScript 2023 on getting a huge JS codebase to zero lint failures with file owners, scorecards and a no-new-errors rule

A lint rule with 7,000 open failures isn't a rule, it's a suggestion everyone has learned to ignore. At Conf42 JavaScript 2023, Chris Ng, senior staff software engineer at LinkedIn, told the story of how his team took a large JavaScript application from that peak to zero lint failures: removing close to 6,000 of them with 55 engineers between November 2021 and January 2023, and learning that most of the hard parts weren't software.

It is a process talk, and a good one, for anyone who owns developer experience in a big repo.

## Why lint rules in the first place?

Back in 2017 his team had a rule that a practice missing from the docs wasn't a real thing: you couldn't block a pull request on a best practice nobody had written down. Lint rules automate that. They run in the IDE, in pre-commit hooks via tools like Husky, and in GitHub Actions on changed files, so the error is caught as early as the developer's setup allows. Prettier handles formatting, ending the bikeshedding; lint rules handle consistency, bugs and migrations.

His bug example is a nice one. Code reads `paging?.start + paging?.count` to be safe when the API omits the paging object. If it comes back as an empty object, that's `undefined` plus a number, so NaN, and ESLint's `no-unsafe-optional-chaining` catches it.

## What does scale look like?

The application had been in production for eight years: over 24,000 application and test files, over 100,000 commits, lines of code growing 21% a year, around 67 human-written pull requests a day, and more than 800 contributors with at least five commits each. At that size, adding rules without fixing old failures just piles them up. At the peak the app had over 7,000 errors sitting there.

The campsite rule doesn't work when the campsite is already a landfill.

## What worked, and what didn't?

They tried three things first:

- **Blocking commits on files with lint failures.** Unpopular, overridable (but overriding emails everyone), and the one that actually stopped the bleeding.
- **Per-rule limits**, such as five allowed instances of `no-unused-vars`. Too much bookkeeping; they only cared that the number went down.
- **A platform review model** with a central group reviewing for standards. It worked sometimes, not reliably.

Blocking commits had a loophole: when a manager, or the manager's manager, wants it shipped today, people code around files full of failures or override. So they added a volunteer task force to own the lint framework, and a lint proposal process with one rule that changed everything: before a rule is enabled as an error, all its existing failures must be resolved. You can enable it as a warning to collect feedback; the exception is a rule that prevents something that has repeatedly taken production down.

Rule authors pushed back: what if there are 1,000 errors, what if I break production fixing them? His answer is that rule authors know best what needs fixing, so they're less likely to break things than a feature team stumbling over the failure mid-sprint. And the bigger lesson: "not all problems are software engineering," Chris Ng said at Conf42 JavaScript 2023. Talk to people, explain why, help them through it.

## Incentives, tooling and a weekly scorecard

His slogan for this part: "Incentives, incentives, incentives." The pieces:

- **One owner per file**, a team rather than a person, so nobody has to hunt down who's responsible.
- **A deliberately basic dashboard.** The first version was an unstyled HTML table, rebuilt nightly by a cron job on someone's VM, using LinkedIn's Checkup task runner to run ESLint and output SARIF, so each failure links straight to its line. It broke failures down by team, by rule, and both.
- **A weekly scorecard email**: green for a week-over-week decrease (or already at zero), yellow for no change, red for an increase. Red usually meant an ownership change or a config or dependency mistake, not a rogue engineer, which was still worth knowing early.
- **Personal shout-outs** to two or three engineers a week, with links to their PRs.

## Does the last 20% matter?

The 80/20 rule showed up on schedule: the first 80% went fast, the last 20% took about as long again, nearly a year. They finished with help from other teams and with task force volunteers fixing stragglers themselves. Zero, he argues, is self-sustaining. In a file full of failures, adding one more feels fine; in a clean file it stands out.

The results: close to 6,000 failures removed, 55 contributing engineers, a 30% increase in perceived code quality in their quarterly surveys, and the rules kept evolving throughout, with over 80 rule or dependency changes from more than 45 contributors in the past year. The 2017 motto got an update: a practice without a lint rule isn't a real thing.

## Who should watch

Platform and developer experience engineers inheriting a repo full of `eslint-disable` comments, and engineering managers who need a plan that doesn't rely on goodwill alone.

## Related Conf42 talks

- Gil Zilberfeld on [refactoring APIs to patterns](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns) at the same event.
- Maksim Zemskov on [scaling a frontend monolith with linted module boundaries](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends), also at Conf42 JavaScript 2023.
- Dan D'Avella on [writing Python codemods](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit) at Conf42 Python 2024.

[Watch Chris Ng's talk](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges)

[Watch the talk on YouTube](https://youtu.be/MK9I0OVh90c).

## Watch the talk

[Road to Zero Lint Failures: Tackling Code Quality Challenges at Scale](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
