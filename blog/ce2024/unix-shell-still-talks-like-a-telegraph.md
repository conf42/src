# The Unix shell ignored cursor movement in 1975 and never caught up

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/unix-shell-still-talks-like-a-telegraph

In short: Ilya Sher (Beame) at Conf42 Chaos Engineering 2024 on why the shell still works like a telegraph, and an interactive, semantic UI to replace it

Your terminal can put the cursor anywhere on the screen, and has been able to since the VT52. Your shell still uses one line of it. Ilya Sher, CTO at Beame and author of Next Generation Shell (NGS), argued at Conf42 Chaos Engineering 2024 that the Unix shell's user interface is stuck in a send-text, receive-text paradigm inherited from the telegraph, and sketched what a shell that understands its own output could do instead.

Sher has used bash since around 1996 and got fed up enough with it in 2013 to start writing his own shell. This short talk is the design argument behind NGS's planned UI.

## What's actually wrong with the shell?

He splits the shell into two things: a programming language and a user interface. The language problems (arcane syntax, error handling as an afterthought, no structured data) are widely understood, and several modern shell projects are working on them. The UI is the part nobody is fixing, so that's the talk.

"The user interface is basically the same as a telegraph," Ilya Sher said at Conf42 Chaos Engineering 2024. You send text, you receive text, and that is the whole conversation.

## How did we end up typing into a telegraph?

The history is a chain of incremental improvements with no rethink. The telegraph became the teleprinter (keyboard plus printer, two of them cross-connected, the TTY). The teleprinter got wired to computers to replace punched cards. Then the video display unit replaced the paper, but behaved exactly like paper: new text at the bottom, everything else scrolls up.

The real breakthrough was the VT52 in 1974 or 1975, which supported cursor movement. Bill Joy responded with vi in 1976, and text editing moved from typing commands such as add text or delete text to editing anywhere on a full screen. The shell's response, per Sher, was nothing, pretty much to this day: "most of the screen is not actually interactive. It's treated like paper." The interactive part is the command line, plus a few lines when completion pops up.

## What would an interactive shell look like?

Text on the screen becomes a representation of objects, a bit like links on the web. The shell tracks which text maps to which object, each with a type, an id and a display name: a file, or an AWS CodePipeline pipeline. Interacting with an object asks every plugin which of them handles that type, and the menu is assembled from their answers, with a default action for a click or Enter.

The bonus material extends this to objects of interest: the shell shows CI/CD runs of pipelines you created or runs triggered by your commit, the way a mail client shows new mail, with editable rules explaining why each item appeared.

## Why does recording have to be semantic?

The usual complaint about web UIs is that you have no record of what you did, and nobody accepts that for serious work. So every interaction must be recorded and shown to the user immediately, at the highest semantic level possible. If you clicked the failed pipeline, the recording should capture the pipeline with status failed, so replaying it tomorrow opens whichever pipeline failed tomorrow. Same for instances: i-123 is meaningless and will be gone soon; you picked it because of a name tag, a VPC or a security group, and that is what should be captured. That's more powerful than shell history.

## Isn't that too much work for a shell?

Sher has a rebuttal for the two usual objections, that a shell has no business doing semantics and that it is too much work: it already does. Shells understand exit codes for basic error handling, and command line completion needs a per-program plugin that understands arguments. That work got done, and understanding output is the same order of magnitude. His comparison is Notepad versus a JetBrains IDE, with vi plus language plugins in between: the more a program understands its data, the more powerful it is.

## Who should watch

Anyone who lives in a terminal and has copy-pasted an instance id from one command's output into the next. It's a vision talk, short and opinionated, not a demo: the UI described is still work in progress in NGS (ngs-lang.org). It sits a little outside chaos engineering, which is part of the fun.

## Related Conf42 talks

- Ishuah Kariuki on [TTY and Linux terminal emulator basics](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics) at Conf42 Golang 2021.
- Jim Lynch on [building CLI tools](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools) at Conf42 Rustlang 2023.

[Watch Ilya Sher's talk](https://www.conf42.com/Chaos_Engineering_2024_Ilya_Sher_unix_shell)

[Watch the talk on YouTube](https://youtu.be/J4_DGkKGWIo).

## Watch the talk

[Unix shell - We can do better now](https://www.conf42.com/Chaos_Engineering_2024_Ilya_Sher_unix_shell) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
