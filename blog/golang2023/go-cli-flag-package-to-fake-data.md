# From flag.StringVar to ten fake people in XML, one commit per slide

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/go-cli-flag-package-to-fake-data

In short: Abhisek Pattnaik (Impelsys) at Conf42 Golang 2023 on building Go CLI apps with the standard flag package, custom values, embed and goroutines

Most Go CLI tutorials either stop at `flag.String` or jump straight to Cobra. At Conf42 Golang 2023, Abhisek Pattnaik, Senior Software Engineer at Impelsys, takes the middle road: he builds a random test data generator that writes XML plus its XSD schema using mostly the standard `flag` package, and every code step is a tagged commit in his repository that matches a slide number.

That last detail makes it a workshop you can actually follow along, rather than a talk you nod through.

## Why build CLIs in Go at all?

His pitch is short. "Go provides reliable, efficient and scalable CLI application development," he says, with a rich standard library for text, files and data, and built-in plus third-party modules for parsing arguments. A single static binary is the rest of the argument.

## How far does the standard flag package go?

Further than most people use it. He starts with `flag.StringVar` and a default of world, for the inevitable greeter, and then works through what the package already supports:

- **Typed values**: strings, ints, booleans, floats and `time.Duration` via `DurationVar`.
- **Aliases**: bind the same variable to `--name` and `-n`. The catch is that the help output lists them as two separate flags, so he brings in `rsc.io/getopt` for cleaner aliasing and usage text.
- **Help when called bare**: check `os.Args`, and if no arguments were passed, print `flag.PrintDefaults()` as if the user had typed `-h`.
- **A name for your tool**: `flag.NewFlagSet` gives the CLI a proper name in its usage output.
- **Custom types**: implement the two-method `flag.Value` interface (`String()` and `Set(string) error`) and a flag like `--address` can parse an address written as street, city, state, pin code and country straight into a struct. `flag.Func` covers the one-off case, such as pulling a number out of an arbitrary string.

The JSON example is the most practical one. An input file has an `aliases` field that is sometimes a comma-separated string and sometimes an array. A custom unmarshaller reads it as `any`, checks which shape arrived, and normalises both into a string slice, all behind a `flag.Var` so the CLI just takes `-i input.json`. He then opens the `flag` package source to show how parsing and the built-in help flags work under the hood.

## How does it turn into a data generator?

The second half builds the actual tool. A min/max random number CLI comes first, then `brianvoe/gofakeit` for realistic fake data: fill a struct with `faker.Struct`, use struct field tags as hints so a street looks like a street, or call faker functions directly. For inspecting the results he recommends `go-spew`, `valast` and `litter`.

`//go:embed` bundles a `person.schema.json` into the binary, which the tool writes out when you pass `--generate`. The layout follows convention: `cmd/` for the entry point, `internal/` for code nothing else may import, and a Makefile that builds into `bin/`.

## How does the concurrency part work?

He generates N people sequentially, then with a `sync.WaitGroup` and one goroutine per record, then with a buffered channel as a semaphore so `-c 3` caps the work at three goroutines at a time (the default is eight). It is the classic bounded-concurrency pattern, shown on a problem small enough to read in one screen.

The finale writes N records to XML with an embedded XSD alongside, refuses to overwrite existing files unless you pass `-f`, and accepts a prefilled `input.json` (scaffolded with `-g`) so fields like first and last name stay fixed while the rest is randomised.

## What should you take away?

His closing advice is the one most CLIs ignore: keep the user experience in mind and "provide clear and helpful error messages when commandline arguments are incorrect." For anything bigger than this, he points to Cobra.

## Who should watch?

Go developers who have written a `main.go` with two flags and want to know what comes next, and anyone who needs a quick fake-data generator for tests. If you already ship Cobra-based tools, the `flag.Value` and bounded-concurrency sections are still worth the time.

## Related Conf42 talks

- Lais Lima on [what she learned creating a CLI with Go](https://www.conf42.com/Golang_2023_Lais_Lima_creating_cli), including a file watcher and interactive prompt.
- Robert Pajak on [goyek, using Go for automation](https://www.conf42.com/Golang_2023_Robert_Pajak_goyek_automation) instead of Makefiles.
- Jayaganesh Kalyanasundaram on [concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners) at Conf42 Golang 2021.

[Watch Abhisek Pattnaik's talk](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps)

[Watch the talk on YouTube](https://youtu.be/vBDkhEA-Lfs).

## Watch the talk

[Building CLI apps using Go](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
