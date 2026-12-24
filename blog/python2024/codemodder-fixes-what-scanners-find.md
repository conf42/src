# Your scanner found the bug a year ago. Codemodder writes the fix

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/codemodder-fixes-what-scanners-find

In short: Dan D'Avella (Pixee) at Conf42 Python 2024 on Codemodder, an open-source framework that turns security tool findings into mergeable Python fixes

Most teams already run a security scanner. Far fewer act on what it finds. At Conf42 Python 2024, Dan D'Avella, Principal Engineer at Pixee and lead maintainer of the open-source Codemodder framework, argues that the fix itself has to be automated, and shows how Codemodder glues Semgrep-style detection to LibCST-based rewriting so the result lands as a diff a developer will actually merge.

## Why aren't security findings getting fixed?

Dan opens with two figures from Veracode's State of Software Security 2024 report: roughly 63% of applications have flaws in first-party code, and 42% of all applications have flaws that persist unremediated for longer than one year. Veracode calls that second number security debt. His point about the first one is that years of attention on third-party dependencies (Log4Shell and friends) let us forget the code we wrote ourselves.

Detection is not the bottleneck. There is no shortage of open-source and commercial scanners, and most people in the audience would admit to running at least one. Some smaller teams run none at all, and senior developers often believe they mostly write secure code already. Either way the backlog stays put, which is why Dan wants fixes applied automatically: merge fixes for the old findings, and catch new problems before they get merged in the first place.

## What makes a codemod different from a refactoring tool?

A codemod is code plus modification. As Dan D'Avella said at Conf42 Python 2024, "a code mod is code that is capable of changing or updating other code." The prior art is real: Facebook's codemod for large refactors with a human in the loop (no longer actively maintained), jscodeshift for JavaScript and TypeScript migrations, and Instagram's LibCST for parsing and transforming Python. None of them were built around security.

Codemodder's philosophy has three parts: fix problems found by other tools, tell a story that teaches the developer why the new code is safer, and keep changes small enough to approve at a glance. "So it doesn't really matter if we propose changes that nobody wants," he said. A fix nobody merges is just a more polite alert.

There are two flavours. Fix-only codemods consume results from tools such as Sonar, CodeQL or Semgrep, usually in SARIF. Find-and-fix codemods run Semgrep with Pixee's own rules, which gives teams without a security practice both halves in one tool. You install it with `pip install codemodder`, point it at a project, and it edits files on disk and writes a CodeTF file describing what changed.

## Which fixes does it ship?

The catalogue was at roughly 40 to 50 codemods. Dan walks through five:

- **Unsafe PyYAML loader** swapped for the safe loader, closing an arbitrary code execution path.
- **defusedxml** in place of the standard library XML parsers, which the Python docs themselves warn against for untrusted data. His personal favourite.
- **Unclosed resources** rewritten as context managers.
- **SQL built with f-strings** turned into parameterised queries.
- **List comprehensions** rewritten as generator expressions where possible, a memory win with a side of denial-of-service protection.

The last three look like trivial diffs and are not: he notes that the logic behind the resource-closing and SQL codemods is far more sophisticated than the change they produce.

## Detector, transformer, metadata

Each codemod has three parts. The detector finds the problem (a parser for external results, or Semgrep run directly). The transformer pipeline, built on LibCST, changes the code. The metadata tells the story: a name like `pixee:python/use-defusedxml`, a one-line summary, and a long-form description kept in a separate Markdown file so it doesn't clutter the code.

The defusedxml codemod exposes the hard part: the fix needs a new dependency. Requirements files are easy, but dependencies can live in `pyproject.toml`, `setup.cfg` or `setup.py`, and Codemodder has to pick the right one. "It's actually a bit harder to solve than the problem that dependabot has because they can just identify existing dependencies and update them," he said.

## Writing your own

The worked example is a secure-random codemod that replaces the `random` module with `secrets.SystemRandom`, using a Semgrep pattern that excludes code already on `SystemRandom`. The `on_result_found` callback calls `update_call_target`, adds the `secrets` import and removes the now unused `random` import. Run against pygoat, a deliberately vulnerable Python web application, the diff looks like a reviewer's suggestion. A simpler API squeezes the same codemod into 20-25 lines, while the lower-level path exposes LibCST's `leave_Call` for harder cases such as flipping `subprocess` calls to `shell=False`. Custom codemods load as plugins from a cookiecutter template.

He closes on open questions, not a roadmap: would developers trust an LLM to make security changes, and would the transparency of open-source rules survive the switch?

## Who should watch

Python developers with a pile of unresolved scanner findings, AppSec engineers tired of filing tickets, and anyone who has written a LibCST transformer and wondered how to make it reusable. It pairs well with [Ukanah Dean on Python security best practices](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities) from the same event, [Safeer C M on SAST foundations with open-source Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep) and [Joseph Hejderup on static analysis for dependency tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools).

[Watch Dan D'Avella's talk](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit)

[Watch the talk on YouTube](https://youtu.be/6FfBDsxIoCE).

## Watch the talk

[Writing Python Codemods for Fun and Profit](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
