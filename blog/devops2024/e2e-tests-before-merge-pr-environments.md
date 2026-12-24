# Run your end-to-end tests before the merge, not after staging

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/e2e-tests-before-merge-pr-environments

In short: Natalie Lunbeck (Shipyard) at Conf42 DevOps 2024 on running Cypress end-to-end tests against an ephemeral environment on every pull request

Most teams run their end-to-end tests after merging, against a staging environment that already holds five other people's branches. At Conf42 DevOps 2024, Natalie Lunbeck, Software Engineer at Shipyard, makes the case for moving those tests in front of the merge: give every pull request its own full-stack ephemeral environment and point the end-to-end suite at it, so the bug lands on the desk of the developer who wrote it, the same day.

It is a short, practical talk: one diagram of the usual workflow, one of the better one, then a live demo with Cypress, GitHub Actions and Shipyard. Shipyard is her employer's product, and the demo uses it; the pattern itself is tool-agnostic.

## Why do end-to-end tests end up on staging?

Her framing of the three test types is the familiar one. Unit tests take an input and assert on the output, cheap enough to run on every commit. Integration tests check a function against its neighbours. End-to-end tests exercise whole application workflows, which means they need a production-like copy of the latest code, and most companies do not have the infrastructure to spin one up per branch. So the end-to-end suite waits for staging.

The result is the loop everyone has lived in. You open a PR, a peer reviews it, it merges, it deploys to staging, and some time later the end-to-end run happens, possibly against several merged branches at once, because a team might only be testing twice a week. QA sifts through the failures, sends you back to the drawing board, and you open a new PR and start the loop again. Lunbeck points out the second-order cost: QA cannot estimate a release date when nobody knows what staging will uncover, and there are often several days between a merged pull request and a test run.

## What changes when every PR gets an environment?

The proposal: attach a full-stack ephemeral environment to every pull request, built from that branch, infrastructure-identical to production including the database, with less data but realistic. Run unit, integration and end-to-end tests against it, and do code review with the running app open next to the diff. Because the environments are GitOps-driven, they shut themselves down on merge.

The ordering detail is the part worth stealing. Tests run first, review second. As she put it, "it's important to loop in your peer after the tests have run, because it really shouldn't be their job to uncover any bugs in your code. They're just really checking for best practices." Staging still runs the suite once more, but by then the only failures left should be features colliding with other features.

## The demo: a Venmo clone with a deliberately broken button

The application is the Cypress team's Venmo clone, a front end and back end defined in a Docker Compose file, with the back end attached to a database. Her Cypress tests are deliberately simple: create a user, sign in, open user settings, fill in an email and phone number, and check that the save button is of type submit.

She first runs the suite from her terminal against the environment URL, then moves it into a GitHub Actions workflow in a fork of the Cypress repo. The Shipyard GitHub Action takes an API token and a bypass token from the repository secrets, authenticates into the ephemeral environment and runs the same Cypress command against it, on every commit and pull request.

Then the fun bit. She opens a PR that changes the submit button to a reset button, pretending it is a cool new feature. The PR gets its own environment, separate from the base one, the end-to-end run fails on exactly that assertion, and staging never sees the breakage. Before pushing the fix she loads a database snapshot from the base environment into the PR environment, so the next run starts from an identical database rather than one littered with the test user from the previous run. Small step, and the one that keeps end-to-end suites from becoming flaky.

## Who should watch

Teams whose QA stage is a weekly queue of surprises, and anyone arguing internally for preview environments who needs a concrete before-and-after workflow to show. If you already run a per-PR environment and gate merges on it, this is a quick confirmation rather than new ground.

## Related Conf42 talks

- Natalie Lunbeck goes deeper on [ephemeral environments](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments) at Conf42 Cloud Native 2024.
- Rob Richardson on [building confidence with Cypress tests](https://www.conf42.com/JavaScript_2022_Rob_Richardson_confidence_cypress_tests) at Conf42 JavaScript 2022.
- Gil Zilberfeld on [Playwright test automation](https://www.conf42.com/JavaScript_2024_Gil_Zilberfeld_26_playwright_automation_testing) at Conf42 JavaScript 2024.

[Watch Natalie Lunbeck's talk](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge)

[Watch the talk on YouTube](https://youtu.be/9QxxNRI7cUg).

## Watch the talk

[E2E Test Before Merge](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
