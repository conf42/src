# git commit --amend does not delete your secrets

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/amend-does-not-delete-your-secrets

In short: Rob Richardson (Cyral) at Conf42 Python 2021 on what lives in the .git folder - objects, refs, hooks, config, index, reflog - built up from an empty repo

Rob Richardson, Developer Advocate at Cyral and Microsoft MVP, spent his Conf42 Python 2021 talk opening every file in a .git folder, starting from an empty directory and a git init. The moment that lands hardest: amend a commit to strip out a secret you checked in, and the old commit, its tree and the blob with the secret are all still sitting in the objects folder. Rewriting history is not deleting it.

There are no slides. It is a terminal, VS Code pointed at the .git folder itself, and a visualiser he wrote, Git Explorer, that draws the object graph. If you have ever typed git commands without knowing what they do on disk, this is the talk that fills in the picture.

## What is actually inside a commit?

He makes one commit and goes hunting in .git/objects. The commit hash's first two characters are a folder and the rest is a file. Open it and you get binary noise, because it is zlib-compressed, so he inflates it with a tiny script of his own. Then he switches to the built-in way: git cat-file -t for the type, -p for the contents.

Three node types fall out. A commit holds the author, committer, timestamp, message, parent and a pointer to a tree. A tree is a directory listing of names, permissions and hashes. A blob is the file content. Each commit of a single root-level file creates three nodes, which is why two commits leave six objects. You only need enough of a hash to be unique, which is why logs show seven characters.

Watching the graph grow explains a lot of Git's behaviour. git add creates the blob straight away, before any commit exists. A commit adds the tree and commit nodes. Identical content is stored once and reused: the same file in two folders is still one blob.

## Why --amend leaves the secret behind

He modifies a file, commits, notices a secret, removes it and amends. git log shows a clean history. Git Explorer shows the orphaned commit still there, its tree pointing at the blob with the secret line.

> "If I've pushed this repository into a public spot, or if I've shared this with anyone, even if it's just on my local machine, I should probably consider those secrets as exposed."

Rob Richardson said that at Conf42 Python 2021. Dangling objects do get collected by git gc eventually, which Git runs on its own from time to time. Even after he runs git gc by hand at the end and everything is packed into one pack file and its .idx, the dangling commit with the secrets is still there. Rotate the key.

## Branches are name tags

The refs folder demystifies the rest. A branch is a file containing a commit hash. HEAD is a file that usually says ref: refs/heads/main, and the scary detached HEAD message just means it holds a hash instead. Tags are the same idea in refs/tags. He moves main with git update-ref, what he calls a ninja move: it does no merge and reconciles nothing, it just picks the label up and drops it somewhere else. A bare repository created as a local server is simply the contents of a .git folder with no working directory, and pushing to it creates remote-tracking refs under refs/remotes/origin.

## Hooks, config, index, reflog

Hooks are shell or Perl scripts with a .sample suffix. Remove the suffix and they fire, pre-commit, prepare-commit-msg, commit-msg and pre-push among them. You cannot commit .git itself, so to share hooks you use a package that symlinks them from a committed folder (he shows a Node one and notes Python has equivalents).

Config cascades: the system file from the Git installer, then the user file in your home directory, then the repository's own, which is where a work email overrides a personal one. .git/info/exclude is a private .gitignore. He tells of one machine that seemed possessed until someone emptied its exclude file. The index, read with git ls-files --stage, maps every working file to a blob hash so Git can skip unchanged files.

Finally, recovery. He moves a branch away from a commit, then gets it back with git reflog, checks out the hash and creates a branch. The reflog keeps a history for HEAD, every branch and every remote, as long as garbage collection has not got there first.

## Who should watch

Anyone who uses Git daily and still treats reset, amend and detached HEAD as superstition. Python developers get a bonus: the hooks section points at tools to share pre-commit hooks across a team.

## Related Conf42 talks

- Dwayne McDaniel on [using git hooks to stop committing secrets](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks) at Conf42 DevSecOps 2022.
- Daniel Oates-Lee on [secrets in git repositories](https://www.conf42.com/DevSecOps_2023_Daniel_OatesLee_git_secrets_repos) at Conf42 DevSecOps 2023.
- Jhonnatan Gil Chaves on [agile efficiency with git](https://www.conf42.com/DevOps_2024_Jhonnatan_Gil_Chaves_agile_efficiency_git) at Conf42 DevOps 2024.

[Watch Rob Richardson's talk](https://www.conf42.com/Python_2021_Rob_Richardson_Git_tools_development)

[Watch the talk on YouTube](https://youtu.be/ADvD-DfSTSU).

## Watch the talk

[The Definitive Deep Dive into the .git Folder](https://www.conf42.com/Python_2021_Rob_Richardson_Git_tools_development) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
