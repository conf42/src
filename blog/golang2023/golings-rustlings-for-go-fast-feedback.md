# Golings teaches Go by handing you broken programs

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/golings-rustlings-for-go-fast-feedback

In short: Mauricio Antunes (Globo) at Conf42 Golang 2023 on Golings, a rustlings-style CLI that teaches Go through small exercises with fast compiler feedback

The fastest way to learn a language is to have its compiler yell at you, early and often. That is the whole premise of Golings, and at Conf42 Golang 2023 its author, Mauricio Antunes, a software developer at Globo, demos it in a short, hands-on talk: install the tool, fix a couple of broken exercises, then write a brand new one live.

If you have used rustlings for Rust (or ziglings for Zig), you already know the shape. Golings is the Go version: a binary plus a folder of small programs that don't compile or whose tests fail, ordered from easiest to hardest. Your job is to make them pass, one at a time.

## Why build it at all?

Mauricio's reason is fast feedback. Books carry the theory you need, but they make you read a lot before you type anything, and experienced developers picking up a new language want to get to the code. "I created golings because I believe in fast feedback while learning new programming language," Mauricio Antunes said at Conf42 Golang 2023. Go, with its quick compiler and clear error messages, is a good fit for that loop.

## How does a Golings session go?

You install the binary with `go install` or grab a release for your OS and architecture, clone the repo, and run `golings run next`. It compiles the next unfinished exercise and prints the compiler error. In the demo the first exercise is about variables: a `Printf` call formats an integer, but the variable it needs has no name. Stuck? `golings hint` prints the hint stored for that exercise in the index file, here a gentle reminder that variables in Go have names.

Once the program compiles and prints what it should, you delete the not-done marker comment from the file, and only then does Golings move you on. Forget the comment and you stay put, which is a neat way to make the learner confirm they understood the fix, not just that it compiled. `golings verify` runs every exercise from the first one onwards and stops at the first that still fails, so you always know where you are.

## The honest limitation, and the workaround

Mauricio is upfront about the weak spot of any tool like this: the checker is the compiler. "It must obey the compiler and if the compiler is happy, you will succeed," he said, so an exercise can pass without the learner doing what the author intended. His fix is plain and practical: write comments in the exercise that spell out the expected output, so the target is clear even when the compiler would accept something else.

## Writing your own exercise, live

The second half of the talk is the part contributors will want. Mauricio adds a third struct exercise on camera: the program must print a person's full name, so the learner has to add a method to a struct. He copies an existing exercise into a new folder, rewrites the message and fields, registers it in the index file with a hint (a skeleton of a method on a struct, enough to point someone at the right chapter of a book without giving the answer away), and runs it on its own with `golings run`.

Golings works with any folder of exercises plus its own index file, so you can build a private course for your team. If your exercises would help other learners, he invites a pull request to the upstream repo.

## Who should watch

People teaching Go, or onboarding a team onto it, and anyone who learned Rust through rustlings and wants the same thing for Go. It is a short, practical demo, not a tour of the tool's internals.

## Related Conf42 talks

- Lais Lima on [building the Golings watch mode](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli) at the same event, the companion piece to this one.
- Miriah Peterson on [learning Go from zero to hero](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go).
- Huseyin Babal on [Go development for beginners](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners).

[Watch Mauricio Antunes's talk](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning)

[Watch the talk on YouTube](https://youtu.be/58JCFkE8BqQ).

## Watch the talk

[golings - a tool for beginners learning golang](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
