# chezmoi keeps one dotfiles repo for every machine, minus the wrong secrets

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/chezmoi-dotfiles-templates-and-secrets

In short: Tom Payne (chezmoi.io) at Conf42 Open Source Showcase 2020 on chezmoi, a dotfiles manager with per-machine templates and password-manager secrets

Your `.gitconfig` wants a different email at work, your `.netrc` holds a password that must never land in a public repo, and you have four machines. At Conf42 Open Source Showcase 2020, [Tom Payne](https://www.conf42.com/Open_Source_Showcase_2020_Tom_Payne_chezmoi_dotfiles_manager), the creator of chezmoi, spent ten minutes showing how his dotfiles manager handles all of that from a single git repo.

It is a short, demo-led talk, and it moves quickly. You come away knowing what chezmoi is for, how its source format works, and why it stores secrets the way it does.

## Why manage dotfiles at all?

Payne's definition: dotfiles are the personal configuration files where you tune Git, your editor, your shell and the rest. If you've put time into them, you want them on every machine, from the home laptop to the work server. A manager gives you a backup when a disk dies, a fast start on a new machine, version control with history and rollbacks, and careful handling of secrets.

## What does the workflow look like?

The demo starts on a freshly installed Mac mini with nothing on it but Homebrew. chezmoi installs from Homebrew (there are also deb and rpm packages, prebuilt binaries and a one-line install script), checks out an example dotfiles repo, previews what it would change, then writes the files.

Then a Linux box using the same repo. He adds a tmux config there and pushes it to GitHub; back on the Mac, one update pulls and applies the change. chezmoi can commit and push automatically, but he does it by hand to show each step.

## Where does the per-machine logic live?

There is no separate config file. The repo maps one-to-one onto your home directory, and a file's attributes are encoded in its name. A `.tmpl` suffix marks a template, so the source of `.gitconfig` can switch on variables: the email chezmoi asked for on first run, your own variables, or built-ins such as operating system and architecture.

Secrets get the same treatment. The `.netrc` source carries a `private_` prefix, so chezmoi writes it with user-only permissions, and it's a template that calls a secret function instead of storing the password. That function talks to password managers: Payne uses LastPass, and 1Password, Keychain and gopass work too. The repo stays readable by anyone; the password only exists on disk where chezmoi put it.

The selling point is separation by machine. As Tom Payne said at Conf42 Open Source Showcase 2020, it means that "your home secrets don't get checked out on your work machine and your work secrets don't get checked out on your home machine."

## Why this one and not another dotfiles manager?

His closing list is concrete. More than 2,600 GitHub stars at the time. It runs on Linux, macOS, Windows, Windows Subsystem for Linux and Termux. It writes real files into your home directory instead of symlinks into a central folder the way GNU Stow does, so leaving chezmoi later is easy. It ships as a single statically linked Go binary, so there's no Python or Ruby runtime to install before you can bootstrap a new machine. It uses Git for the repo, GPG for encrypted files and the password managers' own CLIs. And updates are atomic: it never writes a partial file, so an interrupted update can't leave you with half a `.bashrc`.

It's MIT-licensed, and he describes it as something he wrote to scratch his own itch.

## Who should watch

Anyone who has ever copied dotfiles between machines by hand, or who keeps a dotfiles repo with secrets awkwardly carved out. Ten minutes, well spent, though it's an overview: the docs on chezmoi.io carry the rest.

## Related Conf42 talks

- Haseeb Majid on [using Nix for reproducible Go development environments](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024.
- Leigh Capili on [Cloud Native Nix](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development) at Conf42 Kube Native 2024.
- Ilya Sher on [why the Unix shell can do better now](https://www.conf42.com/Chaos_Engineering_2024_Ilya_Sher_unix_shell) at Conf42 Chaos Engineering 2024.

[Watch the talk on YouTube](https://youtu.be/JrCMCdvoMAw).

## Watch the talk

[chezmoi: Manage your dotfiles across multiple machines, securely](https://www.conf42.com/Open_Source_Showcase_2020_Tom_Payne_chezmoi_dotfiles_manager) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
