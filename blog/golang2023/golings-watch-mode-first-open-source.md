# A watch mode for Golings, and the fsnotify events that went missing

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/golings-watch-mode-first-open-source

In short: Lais Lima (Globo) at Conf42 Golang 2023 on building an interactive watch mode for the Golings CLI as her first open source contribution

Your first open source pull request is rarely a typo fix that merges in an hour. For Lais Lima, a software engineer at Globo, it was a watch mode with an interactive prompt for Golings, a CLI that teaches Go through broken exercises you fix one by one. At Conf42 Golang 2023 she walks through how she built it with fsnotify, goroutines and an infinite loop, and the bug that cost her the most time.

It is a short, honest talk from someone shipping her first contribution, and it is better for that.

## What is Golings, and what was missing?

Golings works like Rustlings for Go. Each exercise is a Go file that does not compile or fails a check. `run` compiles an exercise and tells you whether it passes, `list` shows the exercises available, and `hint` gives you a nudge when you are stuck.

The issue she picked asked for a `watch` command: save the file you are editing and the exercise reruns automatically, while you can still type `hint` or `list` into the same terminal without stopping the watcher. Two jobs at once, which in Go means goroutines and channels.

## How do you watch a directory tree in Go?

Her watcher uses the fsnotify package, which listens to operating system file events. The first surprise: adding a directory to an fsnotify watcher does not cover its subdirectories. Golings keeps each exercise in its own folder, so a watcher on the root saw nothing. The fix was to walk the exercises tree with the `filepath` package and add every directory to the watcher individually.

From there the loop is small. Range over the watcher's events, keep only write events, and push the changed file name into a channel that the function received as a parameter.

## How does the interactive mode share the terminal?

The CLI body creates that channel, starts the watcher, and runs a goroutine that ranges over the channel and reruns the next exercise every time a file name arrives. Because the watcher lives in its own goroutine, the main flow is free for the prompt: a `bufio` reader calling `ReadString` until the user presses Enter, inside an infinite loop, with a `switch` that maps `list`, `hint` and quit to their commands.

It is a good minimal pattern for any developer tool that needs to react to file changes and keyboard input at the same time.

## Which parts were actually hard?

She lists three, and only one is technical.

**Understanding the issue.** She first read it as a request for flags after `watch`, as in a CLI flag that switches modes. It only clicked when the maintainer sent her a video of the same feature in Rustlings. Her lesson is about writing clear issues as much as reading them.

**Finding the time.** Between tech communities, family, content production and work, Lais Lima said at Conf42 Golang 2023 that "it took me about three months to actually finish my contribution." Coming back after a break meant forgetting what she had been thinking, so next time she plans to organise the schedule first.

**The missing events.** In a stripped-down reproduction she saved a file five times and the watcher printed one event before the program finished; in a second run, two saves printed nothing at all. Since a buffered channel should hold every value you send it, she suspected the OS notifications, her machine's M1 chip or her own code. The talk does not claim a root cause, which is refreshingly honest. Anyone who has fought editors that save via rename-and-replace, or event coalescing on macOS, will recognise the shape of the problem.

## What did she take away?

Ask for feedback early: "Maybe they can see things you're not seeing." Learn how Go actually behaves around channels and OS notifications, which her day job rarely touched. And treat open source as active learning, where you read up on something and immediately apply it.

## Who should watch?

Go beginners, and anyone sitting on their first open source contribution and wondering whether it is worth the effort. Experienced gophers will get the fsnotify subdirectory gotcha and a clean watcher-plus-prompt pattern in a few minutes.

## Related Conf42 talks

- Mauricio Antunes on [Golings as a tool for beginners learning Go](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning), the project behind this contribution.
- Abhisek Pattnaik on [building CLI apps with Go](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps), from the `flag` package to concurrent data generation.
- Jesus Espino [dissecting slices, maps and channels](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels) at Conf42 Golang 2022.

[Watch Lais Lima's talk](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli)

[Watch the talk on YouTube](https://youtu.be/peSUrYj8bhs).

## Watch the talk

[What I learned creating a CLI with Go](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
