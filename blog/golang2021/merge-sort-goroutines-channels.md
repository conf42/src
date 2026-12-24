# Learn Go concurrency by making merge sort stop waiting

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/merge-sort-goroutines-channels

In short: Jayaganesh Kalyanasundaram (Google) at Conf42 Golang 2021 on learning goroutines and channels by rewriting merge sort three times

The fastest way to understand Go channels might be to write the same merge sort three times. That is the path Jayaganesh Kalyanasundaram, a software engineer in site reliability engineering at Google, walks in his [lightning talk at Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners): sequential, then goroutines with a WaitGroup, then channels that let the merge start before either half is finished.

It is a short beginner-track talk, and it is honest about where he started. Coming from C++, his first read of Go was C++ performance with syntax closer to Python, with structs plus interfaces standing in for classes.

## Version one: merge sort as a syntax exercise

Merge sort is his standard first program in any new language because it touches functions, variable declaration and slice manipulation in one go. Sort splits the slice at the midpoint, recurses on both halves and calls Merge, which walks the two sorted halves with two indices and copies the smaller element each time. Nothing concurrent yet, just a check that you can read Go.

## Version two: the go keyword, and a wait that costs you

Then he found the go keyword. Having written multithreaded C++ with the threads library, the contrast stuck with him. "Though it wasn't rocket science, it wasn't as intuitive and easy as just using the go followed by the function name," Jayaganesh Kalyanasundaram said at Conf42 Golang 2021.

The second version sorts each half in its own goroutine. A sync.WaitGroup gets Add(2), each goroutine calls defer wg.Done(), and wg.Wait() blocks until both halves are sorted before Merge runs. He takes a moment to explain defer as the last statement to run in its scope, which is exactly what a beginner needs to read this code.

He also points at the weak spot: the merger needs two fully sorted slices, so the program sits idle at wg.Wait(). Concurrency, but with a traffic light in the middle.

## Version three: channels as water pipes

His mental model for channels is a pipe, with a sender at one end and a receiver at the other. The rules he lists:

- A channel has a buffer, the length of the pipe, and it can be zero.
- If the receiver is not receiving, the sender blocks.
- If the sender is not sending, the receiver waits indefinitely.
- The sender can close the channel to say it is done, and the receiver learns that once the data has drained.

The final Sort takes a channel instead of returning a slice, and closes it with defer when done. It creates two buffered channels sized to each half, launches both recursive sorts with go, and Merge reads from both channels as values arrive. Sorting and merging now overlap with no blocking wait. His summary of the journey goes from sequential sort with a blocking merge, to concurrent sort with a blocking merge, to concurrent sort with a non-blocking merge. He points to the Go blog post on sharing memory by communicating as the reason this beats shared memory with lock contention.

## Where channels paid off in real work

The closing anecdote is the most useful part. His team had an internal CLI with one frontend and several backends compiled into a single binary. Each backend call took minutes, and a full run could take half an hour to an hour, which meant staring at a blank screen. Each backend got a channel to the frontend and pushed progress whenever it hit a milestone; the frontend aggregated them for the user. No separate logging pipeline, no extra database.

## Who should watch

Developers who know basic Go syntax and want to see goroutines, WaitGroups and channels click into place on a problem they already understand. It is about ten minutes. People who already use channels daily will not learn much new.

## Related Conf42 talks

- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives), from the same event.
- Chinmay Naik on [concurrency with a gigabyte of real-world data](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) at Conf42 Golang 2024.
- Raghav Roy on [coroutines](https://www.conf42.com/Golang_2024_Raghav_Roy_coroutines) at Conf42 Golang 2024.

[Watch the talk on YouTube](https://youtu.be/SBifB5-9naA).

## Watch the talk

[Concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
