# The snake game is secretly a math lesson

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/snake-game-is-secretly-math-class

In short: Jeronimo Medina Madruga at Conf42 Python 2022 on teaching math with Python, games and music instead of a hundred repeated integrals

Students do not hate math, they just cannot see where it lands. At Conf42 Python 2022, Jeronimo Medina Madruga, drawing on his master's research in mathematics education in southern Brazil, argued that Python's open ecosystem lets teachers connect formulas to things students care about: a character's jump, a Street Fighter frame, a song, a snake game.

He says up front it is a light, non-technical talk: a tour of the problem and the tools, not a deep look at any one library.

## What is wrong with the way math is taught?

His research reading points to a gap. Teachers report that most students do not actually hate math, but they struggle to see where concepts apply. Repetition (hundreds of calculus exercises) and abstraction (x, y, delta, square roots) are the first suspects. Meanwhile assessments such as PISA show many developing countries stalling, while new jobs increasingly sit in STEM. He borrows Seth Godin's line that the economy has changed but the school has not.

The fix he proposes is not burning the books. It is praxis, mixing practice and theory, and making the student the protagonist: project-based learning, gamification, flipped classrooms. He illustrates praxis with Cobra Kai's rival dojos having to teach together, which is a better analogy than it has any right to be.

## Where does the math hide?

His examples are the good part. A quadratic equation stops being a ritual when it becomes the arc of a jumping character or a basketball throw. Fighting games run on frame data, which is arithmetic under pressure. Music is formulas, rhythm and tempo.

## Why proprietary math software does not fit

He is blunt about cost. In Brazil a US dollar was worth almost six reais at the time, so imported hardware plus yearly licences is out of reach for most public schools. Many tools are not translated, which matters where few students and teachers are fluent in English, and school hardware is old, so software must be light and run on Linux. He also compares drill-style tools to the Skinner teaching machine: useful for right or wrong, useless for understanding why an answer was wrong.

## The open toolbox

He deliberately starts outside Python: Logo (over 50 years old), Scratch from the MIT Media Lab, and Sonic Pi for making music in code. Then the Python side:

- Python Tutor, to visualise what a program does with its variables;
- the turtle module, Logo inside Python;
- the math and itertools modules for functions, permutations and combinations;
- JythonMusic as a Python alternative for music;
- BlockPy and EduBlocks, block programming that generates real Python and eases the jump from Scratch;
- Pygame for building games, and Anaconda with Jupyter notebooks as an interactive digital classroom.

"Python should not be seen only as a calculator," Jeronimo Medina Madruga said at Conf42 Python 2022. His argument is that the language matters less than the ecosystem: most of the time a teacher does not need to build anything, only to find the right package and read its documentation.

## The snake game

His closing example is a snake game of about 100 lines, which he says people can write in an hour and a half. Reading keys, direction, speed: it is vectors all the way down. "The snake game isn't only about the snake game, it's about math," he said, and the students often only notice afterwards.

He ends with a reading list: Al Sweigart's Invent Your Own Computer Games with Python, Peter Farrell's Math Adventures with Python, and Amit Saha's work on doing math with Python.

## Who should watch

Teachers and teacher trainers looking for free, Linux-friendly ways to bring programming into math lessons, and developers who volunteer in schools. If you want a Pygame tutorial, this is the map, not the territory.

## Related Conf42 talks

- Tiago Bacciotti Moreira on [Python as an OOP teaching tool](https://www.conf42.com/Python_2022_Tiago_Bacciotti_Moreira_oop_teaching_tool_in_the_Information_systems_course) at the same event.
- Jan Van Wassenhove on [making electronic music with code](https://www.conf42.com/Python_2025_Jan_Van_Wassenhove_code_music_electronic) at Conf42 Python 2025.
- Michael Wehar on [building applications for language learning](https://www.conf42.com/Python_2023_Michael_Wehar_build_applications_language_learning) at Conf42 Python 2023.

[Watch Jeronimo Medina Madruga's talk](https://www.conf42.com/Python_2022_Jeronimo_Medina_Madruga_create_better_math_lessons)

[Watch the talk on YouTube](https://youtu.be/cWaBtz7ihLg).

## Watch the talk

[How to use Python to create better math lessons](https://www.conf42.com/Python_2022_Jeronimo_Medina_Madruga_create_better_math_lessons) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
