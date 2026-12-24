# Rust Unlinked: why half your build can be the linker

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/unlinked-rustc-symbols-static-libraries

In short: Shriram Balaji (Microsoft) at Conf42 Rustlang 2024 on linking Rust by hand: object files, ELF symbols, and the static library route that finally worked.

Cargo hides the linker so well that most Rust developers never meet it, until a build crawls. At Conf42 Rustlang 2024, Shriram Balaji, who works in the Microsoft 365 core team, opens that box: he skips Cargo, compiles two tiny Rust files to object files, inspects their symbols, and tries to link them by hand. His point is that it is worth knowing where the time goes, because in large projects "roughly, uh, half the time could be spent just in the linker".

It is a learning-by-poking talk, not a compiler-internals lecture. He says so up front: he is not a Rust compiler developer, just someone curious who read the rustc code and wrote a blog post about it.

## The compiler is a pipeline, and the linker is the last stop

The first stretch of the talk is a guided tour of what rustc does before the linker ever sees a file. Source goes through a lexer into tokens, a parser turns those into an abstract syntax tree, and the tree is lowered into HIR, where macros expand, `if let` is desugared and names are resolved. Type inference and trait solving happen there too. The borrow checker runs on MIR, which is also where monomorphization generates specialised code for each concrete type, and from MIR the compiler emits LLVM IR and then object files.

He has a good aside on that last step. Generics are called a zero-cost abstraction, but "Even if we say that it's a zero-cost abstraction, it's not technically zero cost because the cost is most likely going to be paid in compile time". Overuse generics and the compiler spends longer monomorphizing.

He also explains that the neat linear pipeline is a simplification: rustc is moving to a query-based model. "A query is effectively a way for asking the compiler questions about itself", with results memoized, which is what makes incremental compilation possible.

## What is actually inside an object file

Then the hands-on part. He writes `foo.rs`, which defines a global set to 5, and `bar.rs`, which reaches for it through an `extern "C"` block and mutates it. A `no_mangle` attribute keeps the symbol names readable. Compiling each with rustc's emit option gives two `.o` files, and `nm` shows what they contain.

The useful lesson is how to read that output. Lowercase letters are local symbols, uppercase are global, and bar's reference to `global` shows up as `U`, an undefined symbol. The ELF layout explains why: text holds code, data holds initialised globals, BSS covers zero-initialised ones, and symtab holds the table. Anything the object file cannot resolve lands in relocation entries, which he describes as "effectively a to-do for the linker saying that these symbols are not there with me".

On Linux the tool to use is `readelf`; he used `nm` on macOS. He also notes the platform differences: ELF on Linux and Unix, Mach-O on macOS, COFF on Windows.

## Linking by hand fails, and the failure is instructive

With `main.rs` calling both functions and printing the global, he invokes `ld` directly instead of going through GCC. It blows up on an unresolved reference to a `core::ops` function. The standard `core` crate ships as an rlib, not an object file, and he found no direct way to link an rlib. The alternative, `no_std`, means writing your own panic handler and building a freestanding binary, which he deliberately does not do.

## The route that works: staticlib and a build script

Rust has a crate type for this. Compile foo and bar as `staticlib` and you get `.a` archives. Unpack one with `ar -x` and the object files are inside, named with an `.rcgu` extension, which he reads as Rust codegen unit. Then a `build.rs` in the project root tells Cargo to look in a target folder for the two static libraries and link them. That, he concludes, is the way it should ideally be done, and the manual detour was there to understand it.

He closes with a peek at the LLVM IR for foo.rs, where the global shows up as a 32-bit integer initialised to 5 and the function stores 10 into it. He is candid that he is no LLVM expert.

## Who should watch

Watch it if you have ever stared at a linker error and nodded politely, or if you want a mental model of rustc's phases before reading its guide. Skip it if you want linker tuning advice or benchmarks: it is an explanation of the mechanism, and the only performance claim is the half-the-time remark.

His reading list is worth the click too: Nell Shamrell-Harrington's borrow checker talk, the rustc guide, Phil Oppermann's write-an-OS-in-Rust series, and Matt Godbolt's talks.

Related Conf42 talks: [Go Containerless on Kubernetes with WebAssembly and Rust](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) by Deepu K Sasidharan of Auth0, and [Using Rust and WASM](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) by Andrey Makarov, both at the same event.

[Watch Shriram Balaji's talk](https://www.conf42.com/Rustlang_2024_Shriram_Balaji_unlinked_rustc_symbols) from [Conf42 Rustlang 2024](https://www.conf42.com/rustlang2024).

[Watch the talk on YouTube](https://youtu.be/2xs6eGgGvog).

## Watch the talk

[Rust Unlinked - A Journey Through Rustc, Symbols, and Static Libraries](https://www.conf42.com/Rustlang_2024_Shriram_Balaji_unlinked_rustc_symbols) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
