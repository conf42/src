# Treat your tech debt like an error budget, and spend it

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/tech-debt-budget-like-error-budget

In short: Alexandre Omeyer (Stepsize) at Conf42 JavaScript 2021 on managing tech debt by size, with ownership, sprint budgets and quarterly business cases

Zero tech debt isn't a goal, it's a sign you're shipping too slowly. At Conf42 JavaScript 2021, Alexandre Omeyer, co-founder and CEO of Stepsize, distils interviews with more than 300 engineering leaders into a practical playbook: sort every piece of debt by size, give each size its own process, and treat the debt you're willing to carry the way SRE teams treat an error budget.

Honest scope: Stepsize sells an editor-first issue tracker for tech debt, and the talk ends with a short pitch for it. The first 90% is product-neutral and useful whatever tool you use.

## What counts as tech debt?

His working definition is short: "tech debt is code that you've decided is a liability," Alexandre Omeyer said at Conf42 JavaScript 2021. It exists because software is written against our current understanding of a problem, and that understanding moves faster than the code. He leans on Martin Fowler twice: software exists in a world of uncertainty, and it can take a year on a project before you understand what the best design should have been.

Using Fowler's technical debt quadrant, he separates debt worth taking on (prudent and deliberate: ship now, deal with the consequences) from mess that shouldn't be called debt at all (reckless: no time for design). The best teams, he says, refuse to file sloppy code under tech debt.

## Why should anyone outside engineering care?

He knocks down three myths: that debt is always bad, that it's only engineering's problem, and that managing it slows you down. "if you have zero tech debt, you should truly ask yourselves if you're going fast enough," he said. Debt never hits zero anyway; one engineering leader he interviewed describes it as entropy in the code base.

The numbers he brings: Gartner's claim that leaders who actively manage tech debt get at least 50% faster delivery; Stripe's finding that engineers spend 42% of their time fixing the past; and Stepsize's own survey, where two thirds of respondents said they'd ship twice as fast with debt under control and 15% said three times as fast. The cost spreads: more bugs, performance issues and downtime create more work for QA, SRE, support and account managers, and in the end unhappy customers.

## Is it a culture problem or a code problem?

Culture first. If paying down debt never helps anyone's career, nobody volunteers. The trait he singles out is ownership, quoting Snyk chief architect Gareth Visagie: ownership is a leading indicator of engineering health. He backs it with Microsoft research on Git history: the buggiest files were those where the main contributor made less than 60% of the edits. But he doesn't argue for one owner per file, which wrecks your bus factor. The target is collaborative ownership: a main contributor with more than half the edits, and the code owned by a team.

## How big should the tech debt budget be?

Teams often set aside 10% to 20% of each sprint, but Alexandre cares less about the exact figure than about how you think about it. Google doesn't aim for 100% uptime; at 99.99% it has about 52 minutes of downtime a year, and leaving that budget unspent is a missed chance to take risks. Debt works the same way: hover near the most you can tolerate, pay back when you're in the red, take on more when you're in the green. To scope it, take the parts of the code base that have debt and overlap them with what the roadmap says you'll touch. Fix the debt that's in your way and leave the rest.

## Small, medium or large?

- **Small**: fix it on the spot as part of the ticket. Follow the Boy Scout rule, and no approval needed.
- **Medium**: fits in a sprint, so it goes through sprint planning just like feature work. James Rosen, an engineering manager at Everlane, pointed out to him how much time PMs spend curating features compared with how little goes into making the case for debt. No wonder so little engineering time ends up on it.
- **Large**: a quarterly session with engineering and product leadership, where engineering managers make the business case: which priorities the debt puts at risk, whether and how fast it gets worse, and what it has already cost. Approved items go on the roadmap like any feature.

He's blunt about the tooling gap: the tech debt epic in Jira, he says, is where thousands of tickets go to die. That is the opening for Stepsize, which lets engineers log debt from the editor, tied to the code, and push it into Jira sprints.

## Who should watch

Engineering managers and tech leads who need language to take tech debt to product, and engineers tired of the one tech debt sprint a year. The size framework and the business-case questions are worth stealing even if you never install the product.

## Related Conf42 talks

- Giulio Vian on [whether tech debt is the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022.
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale), the budget idea where it came from.
- Cristina Buenahora Bustamante on [evangelizing a culture of ownership](https://www.conf42.com/Site_Reliability_Engineering_2021_Cristina_Buenahora_Bustamante_evangelizing_culture_ownership).

[Watch Alexandre Omeyer's talk](https://www.conf42.com/JavaScript_2021_Alexandre_Omeyer_technical_deb_300_engineering_teams)

[Watch the talk on YouTube](https://youtu.be/qZO6m7stVSg).

## Watch the talk

[How to deal with technical debt: lessons learned from 300+ engineering teams](https://www.conf42.com/JavaScript_2021_Alexandre_Omeyer_technical_deb_300_engineering_teams) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
