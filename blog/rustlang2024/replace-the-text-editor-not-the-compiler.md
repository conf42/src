# Replace the text editor, keep the compiler

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/replace-the-text-editor-not-the-compiler

In short: Andreas Moller (toddle) at Conf42 Rustlang 2024 on building web front ends in a visual editor that edits the syntax tree directly, no source text

What if the only thing wrong with visual programming was that it threw away the compiler along with the text? At Conf42 Rustlang 2024, Andreas Moller, co-founder of toddle, argues you can keep everything a language does and swap just the front: instead of typing source code, you edit the abstract syntax tree directly in a purpose-built visual editor. The rest of the talk is a live build of a small news app to show it working.

This is a vendor talk, and honest about it: toddle is Andreas's company and the product on screen. It is also one of the more thoughtful pitches in the lineup, and it is not about Rust, apart from a short aside placing Rust in the history of languages.

## Why has nothing new shown up since the 1970s?

Andreas opens with a deliberately "mostly inaccurate" history: binary, assembly, COBOL as the first compiled language, Lisp with garbage collection, Smalltalk, ML with a strong type system, then C. His claim is that the major paradigms landed in a golden period from roughly the 1950s to the 1980s and we have mostly argued about procedural versus functional versus object-oriented since. He gives Rust a small spot in 2015: it has innovation, but he does not think it fundamentally changed how we think about programming.

From there the question that has bothered him: "when did we decide that a text editor is the best tool for creating visual web applications".

## The compiler pipeline with the front cut off

His model is the ordinary pipeline. Source goes in, a parser makes an AST, the compiler optimizes and checks, and the output is machine code, WebAssembly or, most often for the web, JavaScript. His proposal is to cut the text part off and put a visual editor straight onto the AST. Nothing else is reinvented.

He also explains why earlier attempts, from Grail in 1964 to Visual Basic in 1991, never took over: flexibility (you hit a wall too late), collaboration (mostly single-player, while code collaboration runs through Git) and speed. His argument is that apart from collaboration, none of those need the text to be gone. Performance and expressiveness are not defined by syntax.

## Three editors, not one

The demo makes the design clear. toddle is for web front ends only: "It's not a general purpose language." You bring any back end, even one written in Rust, and use toddle for the front. It splits the problem into three editors:

- A visual editor, Webflow-style, with an element tree, a canvas and style panels.
- A formula editor for pure computations. In the demo he drills from the API result into its data and results to repeat an article card per item.
- A workflow editor for actions with side effects, such as setting a variable on an input event.

That split borrows from functional programming: formulas can run as often as you like because they are side-effect free, while workflows are where state changes. He builds the app against a news API, binds a search variable to the input and adds a 300 millisecond debounce so typing does not hammer the API. The search for news about "Rust" gets a shrug: "probably not, unfortunately, their language yet".

## The bold claim

Andreas said at Conf42 Rustlang 2024: "if you can build it in React, you can build it in Toddle". As evidence he shows a weather app, a drum machine inspired by a Teenage Engineering design, packages shared through a registry (a color picker, a spring animation library) and, finally, the toddle editor itself. Version one was written in React, version two in toddle.

His closing line is personal: after more than 20 years of coding he still finds himself faster in toddle than in a front-end language like React. That is his experience, not a benchmark, and the talk gives no comparative numbers.

## Who should watch

Front-end developers who are curious about visual programming or low-code tools that expose real logic, and language and tooling people interested in the AST-as-editor idea. Skip it if you want Rust code. [Watch Andreas Moller's talk](https://www.conf42.com/Rustlang_2024_Andreas_Moller_web_build_design_development) on the Conf42 page.

## Related Conf42 talks

- [Building Adaptive Web Components with Rust: Responsive Design for Multi-Device Environments](https://www.conf42.com/Rustlang_2024_Nitish_Mehrotra_web_adaptive_components_design) by Nitish Mehrotra (Meta), the hand-coded side of front-end work.
- [Automated Platform Engineering and DevOps in Rust](https://www.conf42.com/Rustlang_2024_Venkatesh_Kunchenapalli_platform_engineering_devops_experience) by Venkatesh Kunchenapalli (Flexport), on tooling that makes starting a project easier.

[Watch the talk on YouTube](https://youtu.be/7bnzpUfZF6A).

## Watch the talk

[A New Way to Build for the Web](https://www.conf42.com/Rustlang_2024_Andreas_Moller_web_build_design_development) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
