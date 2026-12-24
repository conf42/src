# One Go codebase, desktop and phone apps, and no 40 GB SDK first

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/go-gui-apps-with-fyne

In short: Andrew Williams (Fyne Labs) at Conf42 Golang 2024 on building native GUI apps for desktop, mobile and web from one Go codebase with Fyne

Go already made command line tools pleasant to build and ship; Andrew Williams wants it to do the same for graphical apps. At Conf42 Golang 2024, the founder of the Fyne project and CEO of Fyne Labs walks from an empty directory to a markdown editor that runs on a Mac and in the iPhone simulator, gets unit tested without opening a window, and is packaged for the app stores, all with one codebase and the `fyne` command line tool.

## Why is GUI development still so painful?

Williams starts with a short history. Most of today's widget toolkits carry a heavy C heritage: manual memory management, thread handling, and string types designed before Unicode and multibyte runes mattered. The modern alternatives in Go, Rust and JavaScript are often bindings over that same old technology, so they never feel idiomatic. The polished platform toolkits from Apple and Google are large and assume a lot of prior knowledge. His favourite example is a hello world for an unnamed toolkit that needed a 10 GB download and took 40 GB of disk before the first line of code.

The other catch: the vendors with modern toolkits want you building for their platform, not everyone's.

## What does Go bring to the table?

Write once, compile for every target, ship a single binary with no runtime dependencies, and get native performance because the compiler does the work. Andrew Williams said at Conf42 Golang 2024 that Go offers "a great way to lower the barrier of entry to building graphical applications, just like it does command line applications."

Fyne is his attempt to cash that in: an open source toolkit, roughly six years old at the time of the talk, with 23,180 GitHub stars on his slides. It targets Windows, macOS, Linux and the BSDs, iOS and Android, the browser through WASM (nearly complete, with the next release meant to finish it), and embedded devices such as Raspberry Pi kiosks.

## From go mod init to a markdown editor

The setup is honest about its one wart: you need Go 1.17 or newer plus a C compiler, because Fyne talks to the graphics stack natively. Linux usually has gcc already, macOS gets it through Xcode, Windows needs MSYS2 and mingw. Then it is `go get fyne.io/fyne/v2@latest`, an `app.New()`, a window, a label, and `ShowAndRun()`. He warns that some editors auto-import the wrong major version, so check for `v2` in the import path.

The more interesting demo is a markdown editor in a handful of lines: a multi-line entry and a rich text widget side by side in an adaptive grid, with the entry's change callback wired straight into the rich text's markdown parser. The same code then runs in the iPhone simulator, switches to light mode because that is the iOS default, and flips the grid's orientation when the device rotates.

## GUI tests that don't grab your keyboard

Unit testing graphical apps is usually where good intentions go to die. Fyne ships a test package that simulates typing and double-taps on a widget, so a test can type "hello" into an entry, double-tap to select the word, and assert on the selection and cursor column. The test runner executes the app in memory, without real input or output devices, so no windows pop up and the tests are fast.

## Packaging and the stores

The `fyne` CLI fills the gap between `go build` and what each platform expects: `fyne package` builds an `.app` bundle on macOS or an `.exe` with icon and metadata on Windows, `fyne install` puts the app in your launcher, and `-os android` or `-os ios` with an app ID cross-compiles for phones. If the C toolchains get in the way, `fyne-cross` does the builds inside containers. `fyne release` handles signing with Apple profiles and certificates or an Android keystore, and a `FyneApp.toml` file keeps all those flags in source control.

## The rest of the toolkit

The second half is a tour of the `fyne_demo` app: canvas primitives drawn with OpenGL acceleration, bundled icons and light and dark themes, basic and input widgets, forms, and collection widgets (list, table, tree, grid wrap) built on three callbacks so only visible rows get rendered. That is how you scroll through hundreds of thousands of items. The file dialog hands you a URI reader rather than a file path, which is why the same code can stream a document out of iCloud or Dropbox on iOS. Community packages in fyne-x add map and terminal widgets, and FyshOS goes all the way to a Linux desktop where every app is a Fyne app.

## Who should watch

Go developers who have only ever shipped servers and CLIs and wondered what a desktop or mobile app would cost them. It is an introduction with plenty of code, from the toolkit's author, so expect enthusiasm for Fyne rather than a comparison with other toolkits.

## Related Conf42 talks

- Abhisek Pattnaik on [building CLI apps in Go](https://www.conf42.com/Golang_2023_Abhisek_Pattnaik_building_cli_apps), the other half of the single-binary story.
- Thorsten Hans on [serverless WebAssembly with Go](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at the same event.
- Ishuah Kariuki on [terminal emulator basics](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics), for when you want to know what that terminal widget is doing.

[Watch Andrew Williams's talk](https://www.conf42.com/Golang_2024_Andrew_Williams_love_building_apps)

[Watch the talk on YouTube](https://youtu.be/b9JjkNdbhUA).

## Watch the talk

[How Go taught me to love building apps again](https://www.conf42.com/Golang_2024_Andrew_Williams_love_building_apps) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
