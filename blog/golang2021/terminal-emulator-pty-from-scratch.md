# Your terminal is a teletype in disguise, and Go can build one

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/terminal-emulator-pty-from-scratch

In short: Ishuah Kariuki (Hover Developer Services) at Conf42 Golang 2021 on the Linux TTY subsystem and building a small terminal emulator in Go on a PTY

Every time you open a terminal you are talking to a piece of software pretending to be a 1960s printing typewriter. At Conf42 Golang 2021, Ishuah Kariuki, Principal Backend Engineer at Hover, explained [how the Linux TTY subsystem got that way](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics) and then live-coded a working, if rough, terminal emulator in Go: a bash process on a pseudo terminal, two keyboard callbacks and two goroutines.

Half history lesson, half codelab, recorded (by his own admission) slightly out of breath after an evening run. He describes himself as a triathlete in active training, which explains it.

## Why is it called a TTY?

TTY stands for teletype, a printing device resembling a typewriter used to send and receive telephonic signals, popular in the early to mid 20th century. When 1960s computers became fast enough to interact with users in real time, engineers reused teletypes as input and output devices instead of inventing new ones: they were already on the market, people knew how to use them, and keyboard in, paper out fit the bill. His favourite artefact is teleprinter output of the original Oregon Trail from 1971, which ran on a mainframe and was played on paper.

Video terminals such as the VT100, one of the first to support ANSI escape codes, later replaced paper, but the plumbing stayed.

## What sits between the keyboard and bash?

The physical setup is a terminal wired to the computer over a UART, and the kernel-side TTY device has three parts:

- **UART driver**: moves bytes between the terminal and the line discipline, keystrokes in and output back.
- **Line discipline**: buffers what you type until you press enter, handles editing keys like backspace and clear line, and echoes keystrokes back so you can see them.
- **TTY driver**: hands the characters to the foreground process, usually the shell or one of its children.

When hardware terminals gave way to software, the first terminal emulators lived in the kernel too, which made them rigid: nobody could build on top of them. The fix was the pseudo terminal. Emulation moves to userland, the line discipline and session management stay in the kernel, and the link is a pair of files, the PTY master (attached to the emulator) and the PTY slave (attached to the program you want to control). He is careful to separate this from the shell, which is just another userland program, bash or zsh or fish.

## How small can a Go terminal emulator be?

The codelab uses the creack/pty package for the pseudo terminal and the Fyne UI toolkit for the window, and grows in three steps.

First, create an `exec.Cmd` for `/bin/bash`, start it on a PTY slave and keep the returned master. Write `ls` plus a carriage return to the master, sleep a second, read the bytes back and paint them in a label. It works, and the stray carriage return shows up in the output too.

Second, wire the keyboard. Fyne needs two callbacks: one for special keys, so enter sends the carriage return that tells the line discipline the command is ready, and one for runes, which writes every ordinary character straight to the master. A goroutine sleeps a second, reads up to 256 bytes and refreshes the UI. The result is interactive and chaotic: a long-running `ping` only ever shows its latest line, with no history.

Third, split the work across two goroutines. One reads runes from the master through a `bufio` reader into a buffer of lines (a slice of rune slices), starting a new line on every newline character and dropping the oldest once it holds ten. The other wakes every 100 milliseconds, joins the buffer into one string and redraws. Now new commands print in order, with history, and foreground programs stay in the foreground.

Ishuah Kariuki said at Conf42 Golang 2021: "This is a very rudimental terminal."

He is upfront about the gaps: no ANSI escape code handling, no tab, backspace, delete or arrow keys, and no signal interrupts such as Ctrl-C or Ctrl-Z. That last one is the honest answer to the question his abstract asks, why signal interrupts exist; the talk sets up the line discipline that would handle them rather than implementing it.

## Who should watch

Go developers who use terminals all day and have never looked under the hood, and anyone who has wondered what a PTY actually is. If you want escape-code parsing or a production-grade emulator, this is the foundation, not the building. His reading list is a good next step: The TTY demystified by Linus Åkesson tops it.

## Related Conf42 talks

- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) at Conf42 Golang 2021.
- Abhisek Pattnaik on [building CLI apps in Go](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps) at Conf42 Golang 2023.
- Lais Lima on [creating a CLI](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli) at Conf42 Golang 2023.

[Watch Ishuah Kariuki's talk](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics)

[Watch the talk on YouTube](https://youtu.be/A90IyuRkrPs).

## Watch the talk

[Terminal Emulator Basics in Golang](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
