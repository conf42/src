# Python is secure by design, its third-party packages are not

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/bandit-safety-semgrep-for-python-packages

In short: Gajendra Deshpande (Eyesec Cyber Security Solutions) at Conf42 Python 2022 on scanning Python code and dependencies with Bandit, Safety and Semgrep

Python's popularity makes it a target, and the soft spot is rarely the interpreter. At Conf42 Python 2022, Gajendra Deshpande, founder and managing director of Eyesec Cyber Security Solutions, toured three free tools for finding the weak spots in your own code and in the packages you install: Bandit, Safety and Semgrep.

It is a practical, command-by-command introduction, aimed at developers who have never run a security scanner over a Python project.

## Where do the vulnerabilities come from?

His framing is that open source is not insecure because the code is visible. Python, like other big open-source projects, has a large community watching it and bug bounty programmes behind it. The risk arrives with third-party packages written by people who may not know secure coding principles, or published deliberately by attackers.

The abstract puts a number on it: a large-scale static analysis of PyPI by Jukka Ruohonen, Kalle Hjerppe and Kalle Rindell found at least one security issue in about 46% of the packages scanned. In the talk he adds press coverage of dependency confusion via PyPI, packages stealing credit card data, and remote code execution findings.

## Bandit: what does it check?

Bandit parses each file into an abstract syntax tree, runs plugins against its nodes and writes a report. `bandit -r <path>` scans a project; `-p` runs a profile such as shell injection only; `-b` compares against a JSON baseline so known non-issues, like a clear-text password in a unit test, stop showing up.

The plugins are grouped by ID series: B1xx miscellaneous, B2xx framework misconfiguration, B3xx blacklisted calls, B4xx blacklisted imports, B5xx cryptography, B6xx injection, B7xx cross-site scripting. His examples include `assert` and `exec` use, bad file permissions, binding to all interfaces, hard-coded passwords, try-except-pass, Flask with debug left on (B201), certificate checks disabled, weak SSL versions and keys, subprocess calls with a shell, and raw SQL or `mark_safe` in Django. You can also write custom tests with Bandit's decorators.

## Safety: are my dependencies known to be vulnerable?

Safety checks installed packages against Safety DB, an open database of known vulnerabilities in Python packages built from CVEs and changelogs, with an API key option for a commercial feed. `safety check` scans the active virtual environment, `-r requirements.txt` scans a requirements file, and you can pipe in `pip freeze`. His run checked 221 packages and flagged an outdated whitenoise; installing the deliberately vulnerable insecure-package demo pushed it to 222 and added a second finding. The fix in both cases was an upgrade.

He stresses one nuance that is easy to miss: Safety DB lists affected versions, not packages to avoid. Some of the most popular packages appear in it; check which versions are hit and upgrade.

## Semgrep and the house rules

Semgrep is an open-source static analyser for 17-plus languages, with more than a thousand community rules and rules that look like the code they match. It covers OWASP Top 10 classes such as SQL injection and broken authentication, and its online playground is the quickest way in.

His closing guidelines are short. Maintainers should keep their packages secure. Developers should scan dependencies before using them and keep scanning afterwards.

"Periodically scan your environment, that is, even after upgrading it, because the new packages may come up with new vulnerabilities," Gajendra Deshpande said at Conf42 Python 2022.

Beyond that: scan packages before and after upgrades, sign and verify packages with PGP keys, upload with Twine, and install only from trusted sources, never from nulled copies. The abstract also promised a section on GPG signing for PyPI and conda; in the recording it is one line in that checklist.

## Who should watch

Python developers and team leads who want a scanner in CI by the end of the week. Security specialists will know the tools; the Bandit plugin tour is still a handy checklist.

## Related Conf42 talks

- Tzachi Zornstain on [why attackers in code packages get a pass](https://www.conf42.com/Python_2022_Tzachi_Zornstain_attackers_code_packages), the same event.
- Joseph Hejderup on [static analysis for dependency tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools).
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable).

[Watch Gajendra Deshpande's talk](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging)

[Watch the talk on YouTube](https://youtu.be/CrY5GFS53fE).

## Watch the talk

[Security considerations in Python Packaging](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
