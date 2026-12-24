# Your node_modules folder is source code you're allowed to fix

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/read-and-patch-your-node-modules

In short: Daniel Espino Garcia (Mattermost) at Conf42 JavaScript 2023 on reading, debugging and patching open-source dependencies with patch-package

Most developers treat `node_modules` as a black hole you `rm -rf` when things get weird. At Conf42 JavaScript 2023, Daniel Espino Garcia, software design engineer at Mattermost, argued the opposite: it is the most useful folder in your repo, because every dependency in it is readable, debuggable and patchable, and he showed how the Mattermost mobile team uses that to track down bugs, ship fixes before upstream releases and bend libraries to their needs.

The first third is an open-source primer. The rest is practical, with real examples from a React Native app.

## What does open source actually promise?

He starts with misconceptions. Free means freedom, not cost: the Open Source Initiative definition centres on redistribution. The community is not free labour either: people only contribute to a product they've found, used and believe in, and you still have to review the pull requests. And it is not a niche, with around 90% of code out there using open source one way or another by the figures he cites.

He separates fully open source, open core and merely code-available software, and puts Mattermost in the open core camp with what he describes as more than 90% open code under a thin closed layer.

## Can you debug a dependency instead of filing a complaint?

The best story in the talk: the Mattermost app occasionally mixed up images, only on iOS, and only rarely. They narrowed it to a direct dependency, FastImage. With a closed binary, the only move would have been an email to the vendor. Instead they opened the library in `node_modules`, saw that the JavaScript side mostly delegates to a native component, followed the iOS code, and found that FastImage wraps `SDAnimatedImageView` from another library. The bug lived one layer further down.

They didn't fix it themselves, but they could report it precisely in the right repository, and a few versions later it was fixed.

## Is it worth calling flattenStyle yourself?

The same habit answers performance questions that documentation doesn't. Should you flatten styles before passing them to React Native components? Reading the source shows the basic components already call it, so doing it yourself buys you nothing.

What about the cost of `useMemo`? The bundled React code is minified and unreadable, so he takes the long route: find the package on npm, follow the repository link, check you're on the right branch, find `updateMemo`, then locate the corresponding code in your own `node_modules`. His verdict on the overhead is that, in general, it is not much.

## The fix is on main but not released. Now what?

He lists the options when a library bug is fixed upstream but not yet in a release:

- **Wait** for the release. Fine until the bug is time-sensitive or hits a critical path.
- **Install from main.** A bad idea: you want one commit, not every untested change on the branch.
- **Fork and cherry-pick.** Works, but you're now syncing a fork, switching back when the release lands, and switching to the fork again for the next fix.
- **Patch the package.** His favourite.

With `patch-package` you edit the files directly in `node_modules`, run `npx patch-package`, and get a patch file that's reapplied on every install. For the image bug, that let them pull the underlying library fix in without waiting for FastImage to bump its version.

## Patching to change behaviour, not just fix it

Patches also let you disagree with a library politely. `react-native-haptic-feedback` hard-codes its vibration types, and they needed one with a specific duration. Rebuilding the library, forking it or asking the maintainer to add something only Mattermost needs all felt wrong, so they patched it.

The sharper example is WatermelonDB, which Mattermost uses as an alternative to Redux for app state, backed by SQLite. It guards data integrity by refusing to batch records without changes and refusing to update rows with pending changes. Mattermost needed to go around those guards, while still warning the developer, and without loosening them for everyone else. A local patch keeps the dangerous path contained to their app.

His caveat is the one to remember: "remember that you have patched." Before you open an issue on someone's repository, make sure the bug isn't yours.

## Give something back

Openness pays Mattermost back beyond code: localisation contributions, security research through HackerOne bounties, auditable code for customers, community QA during Hacktoberfest, and peers answering each other on the community server. "Mattermost wouldn't be the same without you," Daniel Espino Garcia said at Conf42 JavaScript 2023, addressed to that community. His asks: open your libraries and tools if you can, upstream your fixes as pull requests, and donate to the projects you depend on.

## Who should watch

JavaScript and React Native developers who have never opened a dependency's source, and teams currently maintaining a fork just to carry one fix. Daily `patch-package` users can skip to the stories.

## Related Conf42 talks

- Feross Aboukhadijeh on [what's really in your node_modules folder](https://www.conf42.com/Chaos_Engineering_2022_Feross_Aboukhadijeh_your_node_modules_folder) at Conf42 Chaos Engineering 2022.
- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023.
- Trista Pan on [growing a healthy open-source community](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project) at Conf42 DevOps 2023.

[Watch Daniel Espino Garcia's talk](https://www.conf42.com/JavaScript_2023_Daniel_Espino_Garcia_magic_oss_project)

[Watch the talk on YouTube](https://youtu.be/nIbJ6NnkAio).

## Watch the talk

[How the magic of open source helps our project](https://www.conf42.com/JavaScript_2023_Daniel_Espino_Garcia_magic_oss_project) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
