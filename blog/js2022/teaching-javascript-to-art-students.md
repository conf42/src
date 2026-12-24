# Teaching JavaScript to art students who never wanted to code

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/teaching-javascript-to-art-students

In short: Marcell Endrey (Wise) at Conf42 JavaScript 2022 on what worked teaching code to non-programmers - p5.js, sprites, no semicolons, and a browser sandbox.

If your students will never write code for a living, you can throw out half of what you'd call good practice. At Conf42 JavaScript 2022, Marcell Endrey, Frontend Developer at Wise, describes three semesters of teaching beginner programming to Hungarian university art students (plus one semester of high schoolers), and the deliberate shortcuts that made it work: no `var`, no semicolons, everything global, and sprites instead of coordinates.

The course started in the fall of 2016, when he tagged along as a mentor for a friend's class and then took it over. The university gave him nearly free rein: attendance was mandatory, everything else was his call. So the goal was not a skill level. It was a sneak peek into coding and a feeling of success.

## What does success look like when nobody wants to be a developer?

No exam at the end. Homework every week and a final task, but no fixed point the class had to reach. The mindset was safety: there are no stupid questions, trying beats getting it right first time, and the teacher admits he works by trial and error too. Code, he told them, isn't written top to bottom; you put something out there and massage it until it behaves.

That framing drove the hardest design call. Wrap an awkward framework function in a friendlier helper, and students understand it faster, but they'll never find that helper in the official docs. Marcell chose the bubble: his own conventions and helpers, because walking away believing you can do this mattered more than matching patterns seen elsewhere.

## Why p5.js over Processing?

The circle of people teaching these workshops used Processing, a framework built for teaching beginners. Marcell switched to its JavaScript port, p5.js, even though Processing had the bigger community and tooling. Java's verbosity was the problem: type names like void, String and int are not everyday words for an art student, and you have to remember that String is capitalised and int isn't.

JavaScript let him strip variables down to a name, an equals sign and a value. Dropping `var`, `let` and `const` puts everything in global scope, which he concedes you'd never do in production. But as Marcell Endrey said at Conf42 JavaScript 2022, "understanding variable scope was just too big of a hurdle."

Semicolons went too, via automatic semicolon insertion, since the class would never write the corner cases where it bites. The reason is wonderfully physical: on a Hungarian keyboard many special characters, curly braces included, sit behind AltGr, and students wasted real time hunting for them. If you've ever watched someone search for a backtick, you know.

## Sprites beat coordinate geometry

Why not Python, which the stripped-down code resembles? Because of p5.play, an open-source extension that adds sprites. Processing's own hello-world example has more numbers than letters, which is a hard sell when your message is that you don't need to like maths. Sprites are actors: put one on the canvas, move it, rotate it, change how it looks, let two collide. It is much closer to how people think about things in a space. The idea borrows from Logo's turtle graphics, the first language Marcell learned: if you can drive a remote-control car, you can drive the turtle.

JavaScript also lives in the browser students already use. Open the console on any page and you can change it, which shows how close programming is to everyday life. The console is a REPL, too: tell your sprite to do something, it does it and stays there, and you keep giving instructions. He points out that the official Python tutorial starts the same way, with the interpreter as a calculator.

## Ditch Git for a URL

Previous courses saved code on pen drives or pushed it to GitHub through GitHub Desktop, on shared university machines. Git cost too much time for a first course. Marcell moved everything to JS Bin, an online sandbox: log in anywhere and your programs are there, versioned. Stuck on homework? Send the teacher the URL. Want it on your phone? Open the URL. Nothing to install.

## Did it work?

Honestly, not always. One class didn't want to code at all, even during the course, and that semester failed; he says he gave up on them because they gave up on it. But classes with zero background and some willingness went well, and in one semester his course got the university's highest teacher satisfaction score for groups of 10 to 15 students.

## Who should watch

Anyone running a bootcamp, an intro workshop, or onboarding non-engineers onto a codebase. It's a short, candid talk with a reusable principle: decide what the learner needs to feel, then remove every obstacle that doesn't serve it.

## Related Conf42 talks

- Nahuel Garbezza on [Testy, a testing tool built for teaching](https://www.conf42.com/JavaScript_2021_Nahuel_Garbezza_Testy_testing_tool_teaching) at Conf42 JavaScript 2021.
- Chris Miller and Liz Kaufman of School Of Code on [clean, concise, collaborative code](https://www.conf42.com/JavaScript_2022_Chris_Miller_Liz_Kaufman_clean_concise_collaborative_code), from the same event.
- Victor Lebrun on [canvas pixel transformation](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) at Conf42 JavaScript 2020.

[Watch Marcell Endrey's talk](https://www.conf42.com/JavaScript_2022_Marcell_Endrey_teaching_the_uninterested)

[Watch the talk on YouTube](https://youtu.be/FHM0WToMnSE).

## Watch the talk

[Teaching JavaScript to the uninterested](https://www.conf42.com/JavaScript_2022_Marcell_Endrey_teaching_the_uninterested) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
