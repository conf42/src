# Nine Go gotchas that compile fine and still bite

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/go-gotchas-shadowing-defer-labels

In short: Ranjan Mohan (Menlo Security) at Conf42 Golang 2022 on Go gotchas from variable shadowing and shared slices to defer, loop closures and recover

Go is famously simple, which is exactly why its sharp edges catch people off guard. At Conf42 Golang 2022, Ranjan Mohan, Senior Software Engineer at Menlo Security, ran through a set of Go gotchas, each one a short program that looks innocent, runs, and prints the wrong answer, followed by the fix.

It is a compact, demo-driven talk aimed at beginners and at anyone who arrived in Go from Python or Java with their old reflexes intact.

## Why did my input change?

The opener squares a list of numbers inside a function and prints the original afterwards: it has been squared too. Mohan frames it as pass-by-reference. The precise version is that Go copies the slice header, but the header points at the same backing array, so a function that writes into its input mutates the caller's data. Same root cause in his slicing demo: `names[:2]` has length 2 but capacity 4 and the same address as the original, so writing to the slice writes to the original.

## Why does an all-negative check say true?

A function sets `result := true`, loops, finds a negative number, and inside the `if` writes `result := false`. The colon makes it a new variable in the inner scope, shadowing the outer one, so the function returns true. The fix is plain `=`. "So be careful when redeclaring variables using the shorthand notation," Ranjan Mohan said at Conf42 Golang 2022. Of all the bugs in the talk, this is the one most likely to be in your code right now.

## Strings, operators and overflow

Three quick ones. `len` on a string counts bytes, not characters, so a single visible symbol can report 3; use `utf8.RuneCountInString` when you mean characters. The caret is Go's bitwise NOT when used with one operand and XOR with two, which surprises anyone expecting `!`, `~` or exponentiation.

The third is better. A loop sums numbers, and a `switch` case sets the sum to the maximum unsigned integer and calls `break` when it sees that value. The output is 9, not the max. In Go, `break` inside a `switch` exits the switch, not the loop, so the loop keeps adding and the sum wraps around past zero. The fix is a labelled loop and `break` with the label.

## When does defer read its arguments?

Immediately. He defers a goodbye function with a joined list of names, changes the names afterwards, and the deferred call still prints the original: arguments to a deferred call are evaluated at the `defer` statement, not when it runs. Multiple defers run last-in, first-out, like a stack.

## Goroutines in a loop

The classic: start goroutines inside a `for ... range` loop that print the index and name, and they all print the last element, because the closures share the loop variables. His fix is to copy them into fresh variables inside the loop body; the output then shows every value, in a scrambled order, because goroutines run concurrently. Worth knowing when you watch it today: Go 1.22 changed loop variables to be per-iteration, so on modern toolchains this bug is gone, but you will still meet the copy idiom in older code.

## Recover only works in a deferred call

Finally, calling `recover` next to or after a `panic` does nothing; the panic propagates up the stack and the program dies. Put `recover` inside a deferred function and it catches the panic and hands you its value.

## Who should watch

Go beginners, reviewers who want a checklist of things to look for, and people preparing for Go interviews. It is under 20 minutes, mostly live code, and he planned to publish the samples on GitHub.

## Related Conf42 talks

- Jesús Espino on [how slices, maps and channels work under the hood](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels), also at Conf42 Golang 2022.
- Jayaganesh Kalyanasundaram on [concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners) at Conf42 Golang 2021.
- Liam Conroy Hampton on [memory management in Go](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) at Conf42 Golang 2023.

[Watch Ranjan Mohan's talk](https://www.conf42.com/Golang_2022_Ranjan_Mohan_best_practices)

[Watch the talk on YouTube](https://youtu.be/jKKJ_yXhXVg).

## Watch the talk

[Go - Best practices](https://www.conf42.com/Golang_2022_Ranjan_Mohan_best_practices) at Conf42 Golang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
