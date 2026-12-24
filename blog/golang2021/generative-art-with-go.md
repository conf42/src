# Generative art in Go is simple steps, repeated until it's art

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/generative-art-with-go

In short: Preslav Rachev (PSV) at Conf42 Golang 2021 on making generative art in Go with image.Image, the gg library and WebAssembly

Go is the language of web servers and containers, and Preslav Rachev, founder of PSV, wants you to use it to paint. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Preslav_Rachev_order_and_chaos_create_immersive_generative_art) he tells how he ported his old Processing sketches to Go, why Go's tiny image interfaces suit generative art, and then renders a few pieces live, including one compiled to WebAssembly and running in the browser. The talk grew alongside a self-published book on graphics and generative art in Go, his first product after going solo.

## From Processing to Go

His story starts in the early 2000s with a kid wanting to make video games, first in Pascal, then in Processing, the MIT-born language that simplified Java for artists and non-programmers. His first Processing sketch pulled a colour palette from a source image and scattered semi-transparent rectangles to build a layered effect, the same sketch that later inspired the book. During his master's he studied under one of the German pioneers of computer graphics and art, then spent years as a Java developer.

Go arrived with a job switch in late 2018. He liked its simplicity enough to try translating the old sketches. It worked, and that is the whole origin story.

## What makes art generative?

His own definition: a balance between procedure and randomness, the result of simple steps multiplied many times over, a complex organism of tiny actors interacting sequentially and concurrently. He notes that last part sounds a lot like Go itself. "It's like you don't have to write complex code to achieve complexity," Preslav Rachev said at Conf42 Golang 2021. You write simple things and repeat them, each step building on the one before.

## The standard library gets you surprisingly far

Go's graphics basics fit on one slide: three interfaces. To count as an image, a type implements three methods, and colour is just as small. He calls them the Reader and Writer of the graphics world, and the payoff is composability. Two examples:

- **Filters as images.** A filter wraps its source image and implements the same interface, so it can go anywhere an image is accepted.
- **A circular cutout**, the example also used in Go's documentation, wraps a source and returns zero opacity for every pixel outside the circle.

For real drawing he uses gg, a 2D library whose procedural API feels like Processing: shapes, fonts, basic filters, opacity. It is the main library in his book and, in his words, indispensable.

## A live sketch, from a random photo

The demo sketch takes its palette from a random photo pulled through the Unsplash API, an image nobody looks at, used only for its colours. A set of parameters drives each iteration: canvas size, initial alpha, minimum and maximum polygon edges. Every update picks a random source pixel, finds the matching spot on the canvas and draws a polygon in that colour. Two invented knobs give it character. A stroke inversion threshold adds borders once polygons get small, so the result looks more sketched. Stroke jitter nudges each shape a random distance from its source position. Each iteration shrinks the brush and raises the alpha, and the render speeds up as the polygons shrink.

Because the palette is random, he has no idea what will come out either. The first result is too dark for his taste; the second comes out black and white. Meanwhile a WebAssembly build in the browser draws a Perlin-noise piece that imitates scattered brush strokes, on a site anyone can use to generate their own.

## Who should watch

Go developers who want a weekend project that is not another CRUD service, and creative coders curious whether Go can replace Processing. There is little theory and a lot of showing. For further reading he recommends The Nature of Code by Daniel Shiffman, a Processing book whose ideas carry over to Go, and he flags genetic algorithms as his next topic.

## Related Conf42 talks

- Thorsten Hans on [serverless WebAssembly with Go](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.
- Ishuah Kariuki on [how terminal emulators and TTYs work](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics), from the same event.
- Andrew Williams on [why he loves building apps in Go](https://www.conf42.com/Golang_2024_Andrew_Williams_love_building_apps) at Conf42 Golang 2024.

[Watch the talk on YouTube](https://youtu.be/Z9mRyM6eihI).

## Watch the talk

[Between Order and Chaos: Creating Immersive Generative Art With Go](https://www.conf42.com/Golang_2021_Preslav_Rachev_order_and_chaos_create_immersive_generative_art) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
