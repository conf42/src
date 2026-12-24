# Nine drawing algorithms, one canvas, and a lot of Math.random()

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/algorithmic-art-javascript-canvas-framework

In short: Michael Wehar (Swarthmore College) at Conf42 JavaScript 2022 on nine JavaScript algorithms that draw generative artwork on an HTML canvas

A spiral is a few lines of code away from a straight line: grow the radius, raise the transparency, swap the increment for a trig function. At Conf42 JavaScript 2022, [Michael Wehar](https://www.conf42.com/JavaScript_2022_Michael_Wehar_algorithmically_generated_visual_designs), Visiting Assistant Professor at Swarthmore College, presented a research project with John Mancini, Maya Newman-Toker and Alyssa Zhang: nine JavaScript algorithms that generate visual designs, and an open-source framework you can use to write your own.

It's a short, friendly talk, more creative-coding workshop than conference keynote, and it ends with a live tutorial that turns a dot into a spiral.

## What were they trying to find out?

The team wanted to bring artists and computer scientists together to understand drawing processes, and to see how far programming goes as a tool for making art. Their open questions were plain ones. "What kinds of designs and artworks can algorithms generate?" Michael Wehar said at Conf42 JavaScript 2022. Can they be appealing? And can the drawing process get better from user feedback?

## What do the nine algorithms draw?

Each one is a procedural process that draws lines and basic shapes onto a digital canvas, inspired by mathematical concepts, natural phenomena or artistic trends. The set: Wrapping Paper, Vines and 70's Funk by Alyssa Zhang; Geometric Patterns, Overlapping Tiles and Trees by Michael Wehar; Spiderwebs and Fractals by Maya Newman-Toker; and a Game of Life by John Mancini and Wehar.

Every algorithm takes a list of parameters, and the demo shows why that matters: the same Geometric Patterns code with different parameters produces a different picture. Wrapping Paper overlaps shapes systematically until the result looks like, well, wrapping paper. According to the abstract, they used the algorithms to build a dataset of over 1,000 generated artworks for reviewers to compare and rate, to find which parameter choices people respond to.

## How does the framework work?

The drawing program runs an algorithm on an HTML canvas and shows the image forming in real time. An algorithm is an object with a fixed set of methods: initialize, start, pause, reset and draw one step. The front end calls draw one step on a timer and the picture grows.

The repo, under the Algorithmically-Generated-Artwork organisation on GitHub, has a detailed README and pairs of algorithm and params files. Newcomers should start with the dots example.

## From a dot to a spiral, live

The tutorial is the best part, because it shows how little code a design needs. Wehar starts with the dots algorithm and tweaks its params: transparency to one turns every circle black, radius 50 fills the canvas, a larger speed value adds a delay in milliseconds so you can watch it draw.

Then he edits the algorithm. Track the brush position starting at the centre of the canvas and increment it: a line. Wrap around at the edges: a line that keeps going. Add `Math.random()` noise: a jittery line, and with a bigger x step, stripes. Move x by ten each step and y by ten times the cosine of an angle that cycles from zero to two pi as steps go by: overlapping waves. Finally, grow the circle radius and transparency each step, stop wrapping, change the increment functions, and the canvas draws a spiral.

## Who should watch

Developers who want a gentle way into generative art, teachers looking for a canvas project for students, and anyone who'd like to contribute an algorithm or a pull request to an open-source drawing framework. The team was also looking for reviewers to rate generated images.

## Related Conf42 talks

- [Canvas pixels transformation: beauty comes slowly](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) by Victor Lebrun at Conf42 JavaScript 2020.
- [Infinite Patterns in the Digital Canvas](https://www.conf42.com/JavaScript_2024_Francisca_Beatriz_Medina_Concha_24_algorithmicart_creativity) by Francisca Beatriz Medina Concha at Conf42 JavaScript 2024.
- [Learn BabylonJS to Create Your Own 3D Metaverse Environments](https://www.conf42.com/JavaScript_2022_Griffin_SolotKehl_babylonjs_create_3d_metaverse_environments) by Griffin Solot-Kehl at Conf42 JavaScript 2022.

[Watch the talk on YouTube](https://youtu.be/0Ts7Sa_z69Y).

## Watch the talk

[Algorithmically Generated Visual Designs](https://www.conf42.com/JavaScript_2022_Michael_Wehar_algorithmically_generated_visual_designs) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
