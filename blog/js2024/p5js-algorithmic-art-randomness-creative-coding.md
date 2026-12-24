# setup() runs once, draw() runs forever, and that is enough to make art

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/p5js-algorithmic-art-randomness-creative-coding

In short: Francisca Beatriz Medina Concha (LATAM Airlines) at Conf42 JavaScript 2024 on algorithmic art with p5.js, from Processing's history to fractals and Game of Life

Most of us stopped drawing somewhere around the end of primary school. At Conf42 JavaScript 2024, Francisca Beatriz Medina Concha, UX and front-end leader on the data visualization team at LATAM Airlines, invited developers to start again, with code as the brush: a friendly introduction to algorithmic art and p5.js, the JavaScript library built to put creative coding within reach of artists, designers and beginners.

This is an inspirational talk rather than a coding session. You get the history, the core p5.js model, a catalogue of what you can make, and where to go next. If you have never opened the p5.js editor, it is a good evening's push to do it.

## What makes someone an algorist?

She starts with definitions. An algorithm is a recipe, a step-by-step process; art has resisted definition for centuries. Algorithmic art is where they meet: the artist writes the rules, and the computer produces work that would be impossible or painfully slow by hand. Because the output depends on logic, input and chance, no two runs need to look alike.

The term algorist comes from the artist Jean-Pierre Hébert in September 1995, to describe artists who use their own algorithms as the primary tool of creation. Her slides render his definition as an `if` statement, which is the right way to define a programmer-artist.

## How did we get from Processing to p5.js?

The history is compact and worth having straight. Processing came out of the MIT Media Lab in 2001, created by Casey Reas and Ben Fry as a software sketchbook for artists and designers. John Resig, of jQuery fame, ported it to the browser as Processing.js in 2008. Lauren McCarthy created p5.js in 2013 as a rethinking of Processing for the web. Java and Processing updates in 2014-2015 made Processing.js hard to keep alive, and it stopped active development in 2016. The p5.js online editor arrived in 2018, and both projects remain in use.

Her comparison is fair to both: Processing is Java with its own IDE, faster for heavy computation and good for standalone installations; p5.js lives in the browser, shares a sketch as a URL, and plugs into React, Vue or D3.

## What can you actually make with p5.js?

The programming model is two functions on an HTML canvas. `setup()` runs once; `draw()` runs every frame. Everything else is ordinary JavaScript: variables, loops and logic, aimed at pixels instead of a database. Interaction is a built-in away, with `mouseX`, `mouseY` and key presses, and sound input is possible too.

From there she tours the genres:

- Geometric patterns, mandalas and optical illusions built from loops and transformations.
- Fractals such as the Mandelbrot set or the Sierpinski triangle, via recursion.
- Data visualisation, where data points become part of a composition.
- Nature simulations: particles, flocking birds, growing plants.
- Randomness, through `random()`, so a forest never grows the same tree twice.
- Interactive generation, where the viewer becomes the artist.
- Cellular automata, with Conway's Game of Life as the classic.

"Randomness is a key ingredient in many forms of algorithmic art," Francisca Beatriz Medina Concha said at Conf42 JavaScript 2024. Her favourite examples balance it with control, so every refresh is new but recognisably the same piece.

## Where should a beginner start?

OpenProcessing, where thousands of sketches are published with their source, so you can read, fork and remix. She walks through three of them: one built from repeated shapes and randomness that looks hand-drawn, a particle system pushed around by invisible forces such as gravity or wind, and an abstract piece that mixes randomness with tight parameters. Her references include The Nature of Code and the p5.js documentation.

## Who should watch?

Front-end developers who miss making things for fun, designers curious about code, and anyone teaching JavaScript who wants a more visual first project than a todo list. Experienced creative coders will know the material.

## Related Conf42 talks

- Preslav Rachev on [order and chaos in generative art](https://www.conf42.com/Golang_2021_Preslav_Rachev_order_and_chaos_create_immersive_generative_art) at Conf42 Golang 2021.
- Victor Lebrun on [pixel transformation with canvas](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) at Conf42 JavaScript 2020.
- Alok Kumar on [3D websites with React Three Fiber](https://www.conf42.com/JavaScript_2024_Alok_Kumar_5_3dwebsite_r3f_webdevelopment) at Conf42 JavaScript 2024.

[Watch Francisca Beatriz Medina Concha's talk](https://www.conf42.com/JavaScript_2024_Francisca_Beatriz_Medina_Concha_24_algorithmicart_creativity)

[Watch the talk on YouTube](https://youtu.be/BI6mLiHMeco).

## Watch the talk

[Infinite Patterns in the Digital Canvas: Unleashing Creativity with JavaScript in Algorithmic Art](https://www.conf42.com/JavaScript_2024_Francisca_Beatriz_Medina_Concha_24_algorithmicart_creativity) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
