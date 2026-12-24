# Go gotchas that compile fine, from leaky time.After to non-nil nils

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-gotchas-slices-timers-nil-interfaces

In short: Dmitry Korolev (Avito) at Conf42 Golang 2024 on common Go mistakes with slices, strings, channels, time.After, WaitGroup, mutex copies, defer and interfaces

Go is friendly until a nil interface is not nil. At Conf42 Golang 2024, Dmitry Korolev, Senior Software Engineer at Avito, goes through the mistakes that compile cleanly, pass review and then bite in production: slices that share memory, a time.After that leaks about 200 MB, a WaitGroup used wrong, a copied mutex, a defer that logs zero and an interface that is nil and not nil at once. Each one comes with the reason from the language internals or the docs, and the fix.

It is a dense checklist talk. Mid-level Go developers will recognise at least two of these from their own git history.

## Why does append inside a function not change my slice?

A slice is a small struct, a pointer to an array plus length and capacity, and Go passes it by value. Writing to index zero inside a function changes the shared array, so the caller sees it. But if the slice is full (length equals capacity), append allocates a new array and the slice inside the function now points there; later writes never reach the caller. The same sharing bites when you reslice and append into the original's spare capacity. The built-in copy gives you an independent slice.

The memory version is sneakier. A news scraper keeps the first 100 runes of every article as a preview. The preview slice is 100 elements long, but its capacity, and the whole article behind it, stays alive in the cache. Hello, memory leak.

Why runes at all? Strings are UTF-8 bytes, so slicing and len work on bytes, and the first two bytes of a Chinese greeting are not two characters. Converting to runes fixes that, at the cost of keeping two copies of the text.

## Who should close a channel, and when?

Reading from a closed channel is fine; writing to it or closing it twice panics. So the writer closes. And only close when the reader needs to know, for example a for-range loop over the channel, which otherwise waits forever. "There is nothing wrong with leaving the channel unclosed," Dmitry Korolev said at Conf42 Golang 2024; the garbage collector takes care of it.

## Why does time.After leak memory in a select loop?

The classic: select on an event channel, with a time.After of 15 minutes to warn when nothing arrives. Every loop iteration creates a new timer channel, and per the docs the underlying timer is not recovered by the garbage collector until it fires. With about a million events, at roughly 200 bytes per channel, that is about 200 MB held for 15 minutes. The docs' fix: use NewTimer and Stop it when it is no longer needed.

## The goroutine bugs hiding in one example

The goroutine example starts five goroutines that add 1 to 5 into a sum, expecting 15. The closure captures the loop variable, not its value, so the goroutines often see the last one. Go 1.21 shipped an experiment and Go 1.22 changed loop-variable semantics so it no longer happens, but older code still has it. The same code has a second bug: wg.Add is called inside the goroutine, so Wait can return before some goroutines have even started.

Then a counter struct with a mutex and a map, with methods on a value receiver. Each call copies the struct, mutex included, the copies stop protecting anything and the program dies with fatal error: concurrent map writes. sync types carry a noCopy marker so go vet can flag the copy. Atomics have their own trap: "Operations with atomics are atomic individually, but not atomic collectively," as Dmitry put it. Check that a number is even, print it, and you can print 287.

## Defer, nil interfaces and vendoring

A deferred log of a named return value prints zero, because deferred arguments are evaluated when the defer statement runs, not when the function returns. Wrap it in a closure and it reads the final value.

An interface is a type plus a data pointer, and it equals nil only when both are empty. Return a typed nil pointer as an interface and you get a value that prints nil but fails the nil check.

Last, go mod vendor copies only the packages needed to build and test your module, not the whole library. Dmitry reads that as a hint: a library that hides the calls to an external service inside itself takes control away from the services consuming it.

## Who should watch?

Go developers past the tutorial stage, reviewers who want a list of things to look for, and anyone whose service eats more RAM than it should. Seniors can treat it as a quiz.

## Related Conf42 talks

- Jesus Espino on [dissecting slices, maps and channels](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels) at Conf42 Golang 2022.
- Liam Hampton on [memory management in Go](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management).
- Kirill Parasotchenko on [system design mistakes](https://www.conf42.com/Golang_2024_Kirill_Parasotchenko_system_design_mistakes) at the same event.

[Watch Dmitry Korolev's talk](https://www.conf42.com/Golang_2024_Dmitry_Korolev_common_mistakes)

[Watch the talk on YouTube](https://youtu.be/DMOFOIRZ42g).

## Watch the talk

[Common Mistakes in Golang and How to Avoid Them](https://www.conf42.com/Golang_2024_Dmitry_Korolev_common_mistakes) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
