# Put a Go slice under a microscope and it starts sharing memory

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/slices-maps-channels-under-microscope

In short: Jesús Espino (Mattermost) at Conf42 Golang 2022 on how slices, maps and channels really behave in memory, read straight from the runtime with unsafe

You use slices, maps and channels every day; Jesús Espino wanted to see what they look like from the inside. At Conf42 Golang 2022, the Staff Engineer at Mattermost used `unsafe` to read the Go runtime's own structures out of memory and print them after every operation, showing exactly when a slice reallocates, how a map grows without stalling, and where a blocked goroutine actually waits.

The method is the fun part: a scalpel function casts a pointer to the value into a copy of the runtime's internal struct, a microscope function prints it, and the subject gets poked between prints. Everything is reproducible from his GitHub repo.

## Why does append change the address?

A slice is three words: a pointer to an array, a length and a capacity. An empty `[]int` has length and capacity zero. Append one value and the runtime allocates room for one. Append four more and the array address changes, because the old allocation was full: the runtime reserves a bigger chunk and copies everything over. After five appends the slice has length 5 and capacity 8, so the backing array holds 1, 2, 3, 4, 5 followed by three zeros. Growth is never one slot at a time, because "you don't want to resize the slice with every single insertion," Jesús Espino said at Conf42 Golang 2022.

## When is a subslice a window, and when is it a stranger?

This is the section that justifies the talk. Take `s[1:4]` and its array pointer is exactly 8 bytes after the original's (one int64 in), with length 3 and capacity 7. Write to the subslice's index 0 and the original's index 1 changes. Append 6 to the subslice and it overwrites the original's fifth element, because the subslice's end is not the original's end.

Then append enough to the original to force a resize, and the two silently stop sharing memory: changes to one no longer show in the other. A subslice is a window onto its parent only until either side reallocates. Espino's advice is not to rely on this behaviour for anything, which is the right advice and also the reason to know it exists.

## How does a map grow without freezing?

The map header holds the element count, B (log2 of the bucket count), an approximate overflow-bucket count, a random hash seed, pointers to the current and old bucket arrays, and an evacuation counter. The random seed, generated per map, is one reason map iteration order is unpredictable.

Each bucket holds eight keys and eight values in parallel arrays, plus a few top bits of each key's hash and an overflow pointer. Insert nine entries and B goes from 0 to 1. When one bucket fills before the whole map justifies growing, the runtime chains an overflow bucket instead. Real growth doubles the bucket array, moves the old one to old buckets, and evacuates entries gradually on later operations, so a big resize becomes a period of slight slowdown rather than one long pause. Worth knowing when you read his slides today: this is the bucket design of the runtime at the time, and Go 1.24 later replaced it with Swiss tables.

## Where does a blocked goroutine go?

For channels he dissects a buffered `chan int32` with capacity 4 (an unbuffered channel behaves the same with a zero-sized buffer). The header has the queue count, buffer size, element size (4 bytes), a closed flag, send and receive indexes into a ring buffer, and two wait queues of parked goroutines.

Fill the buffer with four values and the fifth sender parks itself on the send queue. A receiver takes the oldest value, sees a sender waiting, wakes it, and its value drops into the freed slot, so the count stays at 4 while both indexes move one step. Drain the channel completely and the reader parks on the receive queue instead. Close it and every parked receiver wakes up with the zero value.

## Who should watch

Go developers who want a mental model of the runtime that holds up under debugging. His own conclusion is refreshingly modest: you may never need this at work, but the trade-offs the Go team made show up in behaviour that will one day surprise you. His other tip: reading the Go runtime source is less scary than it sounds, and it is how he built the talk; in his words, "reading the go runtime code is not complicated."

## Related Conf42 talks

- Liam Conroy Hampton on [memory management in Go](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) at Conf42 Golang 2023.
- Piyush Verma on [Go's concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) at Conf42 Golang 2021.
- Marco Marino on [the Go memory model, profiling and optimization](https://www.conf42.com/Golang_2024_Marco_Marino_performance_memory_optimization) at Conf42 Golang 2024.

[Watch Jesús Espino's talk](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels)

[Watch the talk on YouTube](https://youtu.be/VfAff-aBpNg).

## Watch the talk

[Dissecting Slices, Maps and Channels in Go](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels) at Conf42 Golang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
