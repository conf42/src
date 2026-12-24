# Python packaging for busy people: use uv, and maybe pixi for Conda

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/python-packaging-advice-just-use-uv

In short: Dmitriy Volkov of Palisade Research at Conf42 Python 2025 on the pain points of pip, Poetry and conda-lock, and why his one-line advice is to use uv.

Some talks bury the lede. [Dmitriy Volkov](https://www.conf42.com/Python_2025_Dmitriy_Volkov_packaging_busy_people) of Palisade Research puts his in the first two minutes at Conf42 Python 2025: if you take one thing away, use uv. The rest of the talk earns that advice by walking through what goes wrong with pip, Poetry and conda-lock when you want an environment that still builds a year from now.

He is upfront that the talk includes opinions, and it is short, under ten minutes. Note that the abstract mentions the GIL-free future and AI speeding up CPython; the recording sticks to packaging tools.

## Where he is coming from

Volkov used to do build engineering on large polyglot projects, among them TON and KasperskyOS, the kind of codebase where C, Go and Rust submodules all have to build together and developers are unhappy when they don't. His goal there was to let people ship faster, and this talk applies that to Python projects.

## Specifying dependencies is solved; tools are not

His map of the space has two halves. The way to declare dependencies has converged: you can always use `pyproject.toml` and be fine. The tooling around it has not: there are about ten competing tools, and pip still works, which is part of the confusion.

He then climbs the ladder of needs. Install a library: `pip install`. Share with friends: `requirements.txt`. Still working in six months when NumPy updates: write down the version. Keep the environment synced automatically: a virtualenv manager. And then reproducibility, where it gets subtle. A pinned version is only guaranteed on PyPI, which won't let you replace a version once uploaded. Practitioners pull packages from elsewhere too, such as PyTorch from its own index, so if you want the project to behave the same in a year you should pin a hash.

## The grievances, tool by tool

- **pip and pip-tools.** Old pip could install incompatible packages and leave you with a broken environment (fixed in newer versions). The endorsed way to lock is to generate a lock file on each platform separately, so macOS, Windows and Linux each need their own build box committing lock files. And the documented secure way to use pip relies on a flag that disables pip's own dependency resolution, because you are supposed to have resolved and locked everything beforehand.
- **Poetry.** He wanted to love it. No built-in command to upgrade dependencies; differences from pip in how `pyproject.toml` is implemented that will bite you; and for about a year in 2022, interrupting `poetry install` or running two in parallel corrupted the cache. That was when he quit Poetry.
- **conda and conda-lock.** Conda's slowness is a meme (he cites two million Google hits for "conda slow"), which the libmamba solver improves. conda-lock also ships a vendored Poetry to handle pip requirements, which can lag years behind, doesn't behave like pip, and has been known to interfere with a global Poetry install.

## The praise: uv is fast enough to disappear

uv solves several of these problems through its design choices, and it is very fast, fast enough that he runs it from direnv on every directory change, something he couldn't do with pip and would never try with Conda. The caveat: uv has been iterating on its format without a stable API, so things occasionally break. He finds the time spent on those breaks trivial next to the time he lost to everything above.

His summary fits on a sticky note: instead of pip, uv. Instead of Conda, consider pixi, which he says the conda-lock developers are considering recommending in its place.

## Who should watch

Anyone maintaining a Python project with more than one contributor or more than one platform, and especially people still choosing between Poetry and pip-tools. It is eight minutes that may save you an afternoon.

## Related Conf42 talks

- [Security considerations in Python Packaging](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging) by Gajendra Deshpande at Conf42 Python 2022, on why hash pinning matters beyond reproducibility.
- [Your trusty Python package: TTPs of attacks on OSS in Python](https://www.conf42.com/DevSecOps_2023_Leonid_Akinin_trusty_package_ttps_oss_python) by Leonid Akinin of EPAM Systems at Conf42 DevSecOps 2023.
- [Oops, there's somebody in my package manager!](https://www.conf42.com/DevSecOps_2022_Thomas_Chauchefoin_Paul_Gerste_somebody_in_my_package_manager) by Thomas Chauchefoin and Paul Gerste of SonarSource at Conf42 DevSecOps 2022.

[Watch Dmitriy Volkov's talk](https://www.conf42.com/Python_2025_Dmitriy_Volkov_packaging_busy_people) or the [YouTube recording](https://youtu.be/YD6S68UqGyc).

## Watch the talk

[Python packaging for busy people](https://www.conf42.com/Python_2025_Dmitriy_Volkov_packaging_busy_people) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
