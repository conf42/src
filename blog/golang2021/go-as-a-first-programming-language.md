# Go is a great first language, once you hide the terminal

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/go-as-a-first-programming-language

In short: Miriah Peterson (Weave) at Conf42 Golang 2021 on teaching Go to people who have never coded, with a free, open source zero-to-hero course

Go's learning material assumes you already know what a function is and where your terminal lives. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go), Miriah Peterson, a data engineer at Weave, argued that Go is actually an ideal first language for complete beginners, and that the real barrier is the tooling around it. Her answer is a free, open source tutorial that teaches programming first and the Go toolchain second.

She speaks from experience. Go was the first language she used professionally, learned at her first tech job. "if anybody ever asks me, I say my first programming language was Go, which is very, very uncommon," Miriah Peterson said at Conf42 Golang 2021.

## Why is Go hard for beginners if the language is simple?

Her diagnosis: the official resources target people who have used a command line before and understand types and functions. Hello World in most languages means pressing a button. In Go, a newcomer first has to install a binary, set up a GOPATH, and learn to run the go tools. Each step raises the bar before a single line of code runs.

The usual workaround is a paid bootcamp or course, which she sees as a real problem for people from low-income backgrounds, people working full time or single parents. Her alternative is what she calls open source learning: the same free blog posts, tutorials and examples experienced developers rely on every day, but written for people who are just coming in.

## Teach programming in the playground, the toolchain later

The course, [published on GitHub Pages](https://soypete.github.io/Golang_tutorial_zero_to_hero/), runs in a deliberate order. Part one is plain programming, done in Go Playground or Go Play Space so nobody has to install anything: Hello World dissected line by line, then types, functions, conditionals and loops. She avoids the term control flow on purpose, because computer-science vocabulary is one more barrier. Conditionals come straight after functions, which is where learners start to feel they can tell a program what to do. Loops come last, since you need everything before them to use them well.

Only then does the terminal show up. Her own fear when starting out was concrete. "I thought I was going to click a wrong button. I thought I was going to nuke my computer," she said. Part two covers bash basics (pwd, cd, cp, mv, rm), Git, installing Go with the right paths, and picking an editor. She recommends VS Code to beginners while admitting she uses Vim herself. She also points out that people from bootcamps often have never touched a terminal, which costs them jobs.

Part three writes a small Go server using only the standard library, a chat server, so the first real project is an API that prints messages and lives in Git.

## From writing code to being employable

The title promises a hero, not just someone who can write code, so the later parts cover what makes someone hireable:

- **Dependencies** with Go modules and pkg.go.dev, using a library outside the standard library (testify, a mock server, or in her case machine learning libraries).
- **Checking your code** with go vet, gofmt and goimports, plus the strict community linting habits Go developers are known for.
- **Testing** with go test and the built-in coverage tool, with the lesson that testable functions are small and do one thing. She built a simple web crawler on her Twitch stream as the practice project.
- **Deploying** a service in a Docker container, and stopping there. Cloud and servers are left for learners to explore.

She is upfront that the course is unfinished and has no education theory behind it, only her own path. Contributions are the point: someone needs to write the Chromebook section, for example, because a cheap Chromebook may be the only machine a learner has. The next planned feature is an embedded playground so readers can run code beside the text.

## Who should watch

Anyone mentoring a career changer, running a meetup study group, or wondering whether Go is a sensible first language. It is a short, opinionated talk about curriculum design, with no deep Go internals. Experienced Gophers will mostly find a contribution opportunity.

## Related Conf42 talks

- Huseyin Babal's [Go development guide for beginners](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners), from the same event.
- Mauricio Antunes on [Golings, a tool for learning Go](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning) at Conf42 Golang 2023.
- Francisco Daines on [testing 101 in Go](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) at Conf42 Golang 2022.

[Watch the talk on YouTube](https://youtu.be/4cRqm8sSUjs).

## Watch the talk

[Go from Zero to Hero: Learning Go when you don't know how to code](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
