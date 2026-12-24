# Your Python build probably isn't reproducible. Bazel gets you most of the way

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/bazel-hermetic-python-builds

In short: Gaspare Vitta (FCA Fiat Chrysler Automobiles) at Conf42 Python 2021 on hermetic, reproducible Python and Flask builds with Bazel

Run the same commit on two machines and you will most likely get two different builds. At Conf42 Python 2021, [Gaspare Vitta](https://www.conf42.com/Python_2021_Gaspare_Vitta_Reproducible_Builds_Bazel), CI/CD Engineer for Autonomous Driving at FCA Fiat Chrysler Automobiles, showed how Bazel makes a Python project hermetic down to the interpreter, built a Flask app that hashes identically across clean builds, and then admitted, to his credit, that it still wasn't fully reproducible.

That last twist is the reason to watch. Most build talks stop at the green checkmark.

## What counts as reproducible?

He uses the Reproducible Builds project's definition: given the same source code, build environment and build instructions, anyone can recreate bit-by-bit identical copies of all specified artifacts. The pay-off is a smaller attack surface, knowing exactly which sources an artifact came from, and much faster builds because intermediate artifacts can be cached safely.

Two enemies stand in the way. The first is inputs that aren't source code: compilers, build tools, third-party libraries. Every reference has to be unambiguous, pinned to an exact version or hash, and ideally checked into source control. That's what hermetic means, and it buys you cherry-picking: check out a two-month-old release, fix a bug and rebuild it with the compiler it was built with, not today's. The second enemy is internal randomness. Timestamps are the usual culprit, and he's blunt about them: you're already tracking the environment in version control, so get rid of them. Initialise your variables too.

## How does Bazel enforce it?

Sandboxing. Bazel runs each action in a working directory that contains only the declared inputs, so a compiler can't wander off and read something you forgot to list; undeclared input means a failed build. Caching is the other half, and he cites up to 50 times faster repeated builds.

The walkthrough builds everything from the WORKSPACE file:

- **The interpreter itself.** An http_archive rule downloads the Python 3.8.3 tarball from python.org, pinned by SHA-256, and runs configure, make and make install as patch commands. The host Python is never used.
- **Python rules.** rules_python 0.1.0, also fetched by hash.
- **A toolchain.** py_runtime points at the freshly built interpreter, py_runtime_pair wraps it (Python 3 only), and register_toolchains goes at the very end of WORKSPACE, a placement he stresses.
- **Dependencies.** A requirements.txt with every package, child dependencies included, pinned with hashes, loaded through pip_install with the interpreter target overridden to the one Bazel built. No virtualenv, no manual pip install: you list deps on the target and you're done.

A small pytest target checks that the running interpreter is the Bazel one and the version is 3.8.3. Then a Flask app prints both interpreters side by side: Bazel's 3.8.3 and the 3.8.5 from pyenv on his Mac.

## So is it reproducible?

He builds, takes the MD5 of the binary, runs bazel clean --expunge_async, builds again from scratch, and gets the same hash. Done? Not quite. Building Python through patch commands means it's compiled with whatever GCC and system libraries the host has, and those aren't pinned. His three ways out: run Bazel inside a Docker image with a pinned GCC, check in a precompiled interpreter binary, or use Nix and its Bazel rules to bring system packages in hermetically.

"From now on, don't take for granted that your build is reproducible, since most probably is not," Gaspare Vitta said at Conf42 Python 2021. The example code is on GitHub at gasparev/reproducible-python-bazel, ready to reuse as the base for your next project.

## Who should watch

Python teams in regulated or safety-critical work (he builds for autonomous driving, where knowing exactly what went into a binary isn't optional), monorepo owners eyeing Bazel, and anyone whose CI has ever behaved differently from a laptop. It's code-heavy: expect Starlark, not slides about philosophy.

## Related Conf42 talks

- Eugene Khabarov on [when Bazel is enough](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel) at Conf42 Golang 2024.
- Haseeb Majid on [using Nix for reproducible environments](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024, the escape hatch Vitta points to.
- Milecia McGregor on [reproducible experiments for better ML models](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models) at Conf42 Python 2022.

[Watch the talk on YouTube](https://youtu.be/vrojmYRHxwY).

## Watch the talk

[Reproducible Builds with Bazel](https://www.conf42.com/Python_2021_Gaspare_Vitta_Reproducible_Builds_Bazel) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
