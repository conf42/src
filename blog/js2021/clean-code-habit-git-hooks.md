# Clean code is a habit, so let a Git hook build it for you

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/clean-code-habit-git-hooks

In short: Karan Balkar (LTI) at Conf42 JavaScript 2021 on making clean code automatic with Husky hooks, ESLint, Prettier, commitlint and nvm before the first feature

Clean code doesn't fail for lack of principles; it fails because nobody checks before the commit. At Conf42 JavaScript 2021, Karan Balkar, a software engineer at LTI who builds React Native apps, argues that writing clean code has to become a habit, and that the reliable way to build the habit is to wire it into the repository: Husky Git hooks, ESLint, Prettier, commitlint and a pinned Node version, all set up before development starts.

This is an introductory talk, and it says so: it skips the why and what of clean code and goes straight to the how, at the level of setup commands rather than war stories.

## Why does code that works still disappoint?

Karan walks through a typical day: commit, pull request, review comments, refactor, approval, pipeline, QA, production. When the release goes live, it feels like the job is done. His point is that this flow quietly rewards working code over maintainable code. Developers focus on making it work, little time goes to refactoring, and there are few or no pre-commit checks. Principles such as DRY, KISS, SOLID and separation of concerns are known, but teams tend to adopt them near the end of a project, or after launch.

## What does habit psychology have to do with linting?

He borrows the four-stage habit loop popularised by James Clear (cue, craving, response, reward) and maps it onto code. The cue is the mechanical stuff: dead code, unused variables, formatting, custom rules. The craving is maintainable code with fewer bugs. The response is the tooling: Git hooks and linters. The reward is consistency, saved effort and cost, and higher quality. "writing clean code also needs to be, or become a habit," Karan Balkar said at Conf42 JavaScript 2021, and the trick is that a hook doesn't need willpower.

## What goes in the toolbox?

- **Husky** runs scripts on Git events such as pre-commit and pre-push. He recommends the then-current version 6 over version 4: the setup changed significantly and is less tied to the JavaScript ecosystem. Running npx husky-init adds a prepare script that calls husky install.
- **A pre-commit hook running ESLint with the fix flag**, so whitespace and variable declaration problems are cleaned up before code is committed.
- **ESLint and Prettier**: ESLint finds problems without running the code, Prettier formats it. Create React App already ships an ESLint config, and rules live either in an .eslintrc file or an eslintConfig field in package.json.
- **commitlint** with the conventional config, because meaningful commit messages are, in his words, one of the most often neglected tasks, and they are what lets someone trace an issue years into a project.
- **nvm** to pin the Node version per project (his example is 14.17.3), so developers on Windows, Linux and macOS stop hitting dependency and version conflicts.

## When should a team set this up?

Before the first feature. His closing advice is that teams should configure the environment and the clean-code tooling before development begins, and that "refactoring should definitely be made a continuous process" rather than something left for the end. If the hooks exist on day one, nobody has to argue about them on day ninety.

## Who should watch

Developers and leads setting up a new JavaScript or React project who want a checklist of guardrails, and juniors who haven't met Git hooks yet. If your repo already runs lint-staged in CI with conventional commits, you won't find anything new; the value here is the habit framing and a compact setup list, not depth on any one tool.

## Related Conf42 talks

- Chris Ng on [zero lint failures and code quality](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges) at Conf42 JavaScript 2023, the same idea at a much larger scale.
- Chris Miller and Liz Kaufman on [clean, concise, collaborative code](https://www.conf42.com/JavaScript_2022_Chris_Miller_Liz_Kaufman_clean_concise_collaborative_code).
- Aleksandr Guzenko on [architectural debt and Feature-Sliced Design](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode).

[Watch Karan Balkar's talk](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code)

[Watch the talk on YouTube](https://youtu.be/4zhBnBwPsm8).

## Watch the talk

[Clean code is no longer a myth](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
