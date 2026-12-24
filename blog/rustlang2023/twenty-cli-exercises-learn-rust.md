# Twenty small CLI tools are a better Rust tutorial than a big project

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/rustlang2023/twenty-cli-exercises-learn-rust

In short: Jim Lynch at Conf42 Rustlang 2023 on learning Rust through 20 small, test-driven CLI exercises, from argument parsing to a travelling salesman solver

The fastest way out of tutorial purgatory is a pile of small, finished programs. At Conf42 Rustlang 2023, [Jim Lynch](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools), a software engineer with about ten years in the trade, walks through his open source set of 20 Rust command line exercises, each one small enough to finish in an evening and each one a reason to write tests.

He's upfront about where he's coming from. "I wouldn't consider myself a rust expert," Jim Lynch said at Conf42 Rustlang 2023, after a language path that went from ActionScript 3, Java and VBA through TypeScript and Clojure to Rust. That makes this a good first talk for people who have read the book and still haven't shipped anything.

## Why a CLI tool, of all things?

Because it's what `cargo new` gives you anyway. A command line tool is the default project shape, it's small and isolated, and it lets you practise one thing at a time. In his words: "These CLi tools are usually small, isolated projects, which makes it easy to just practice one specific thing."

There's also a practical payoff. Rust has no garbage collector or virtual machine to boot, so a CLI written in it starts instantly. Tools in Go, Python or Node.js often carry a split second of startup delay, and Jim points out that some people find exactly that annoying. He also brings up the well-known Discord post about moving a service from Go to Rust, where garbage collection showed up as regular latency spikes.

## The exercises are really about testing

The part worth stealing is the framing. Each exercise is a chance to practise "not just writing the rust code to complete the task, but also to practice writing automated tests to make sure your rust code works." The slides push it further: use the exercises to practise TDD.

His practical advice is to put tests where Cargo expects them:

- Unit tests live in the same file as the code they test, for example `src/lib.rs`, under `#[cfg(test)]`.
- Integration tests go in a `tests/` folder next to `src/`.
- Get used to the testing macros such as `assert!`.

The README in the repo also shows how to get code coverage with tarpaulin and, if you want to get serious, mutation testing.

## What's in the box

Every exercise has the same parts: a title, a made-up real-world backstory, the goal, suggestions for tests, a list of the skills it practises, sometimes a bonus idea, and a hints file for when you're stuck. The idea is to build your own Rust toolbox, a folder of working snippets you can copy from next time.

The 20 exercises climb gently:

- **Basics**: hello world, splitting code across files and modules, argument parsing with positional args and long or short flags, reading environment variables (so your API keys never end up hard-coded and pushed).
- **Text and data**: a table of chairs rendered in the terminal, Fibonacci, an apology letter generator with placeholders and file I/O, a birthday countdown with date handling.
- **Interactive**: a yes/no prompt that waits for input, an agile stand-up questionnaire, a pizza order, a higher-or-lower guessing game and a five-letter word game.
- **Real-world I/O**: an image resizer, a GitHub project scaffolder, a JSON GET request, reading and writing an S3 bucket, database CRUD with any database you like, and an audio stutter effect.
- **The finale**: the travelling salesman problem over a weighted graph.

## How to use it

Fork [rust-cli-exercises](https://github.com/JimLynchCodes/rust-cli-exercises) so you can push your own solutions, install the toolchain with rustup, then run `cargo run` and `cargo test` in each project. The exercises are independent, so do them in any order. His own answers live in a separate [rust-cli-examples](https://github.com/JimLynchCodes/rust-cli-examples) repo, which he describes as his personal solutions rather than the only or best ones. Both are MIT licensed, and he would like more contributors, from typo fixes to new exercises. For the database exercise in particular he'd like to see examples against lots of different databases.

## Who should watch

People learning Rust who want a structured set of small wins, and anyone who mentors juniors and needs a ready-made exercise list. It's an overview of the exercises, not a live-coding session. Rust veterans can skip it.

## Related Conf42 talks

- Joe Skeen on [falling in love with unit testing](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing), also at Conf42 Rustlang 2023.
- Abhisek Pattnaik on [building CLI apps](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps) at Conf42 Golang 2023, for the Go side of the same idea.
- Lais Lima on [creating a CLI](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli) at Conf42 Golang 2023.

[Watch Jim Lynch's talk](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools)

[Watch the talk on YouTube](https://youtu.be/MgaXliEYVCU).

## Watch the talk

[Learn Rust By Building CLI Tools](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
