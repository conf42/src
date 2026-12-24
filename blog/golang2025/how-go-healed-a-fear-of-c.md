# How Go cured one engineer's fear of C and pointers

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/how-go-healed-a-fear-of-c

In short: Namkat Cedrick of Iknite Studio at Conf42 Golang 2025 on writing C on paper, finally getting pointers in Go, and building a Go community in Central Africa.

Namkat Cedrick learned C by writing it on paper, closing his eyes and hoping it would compile. At Conf42 Golang 2025, the tech lead at Iknite Studio, who also runs the Central African Go community, told the story of how Go, a language that looks a lot like the C he had come to dislike, changed how he saw programming and opened up his career.

This is a personal talk, not a technical one. There are no benchmarks and no code on screen; it's about perspective, and it's warmer for it.

## The volatile memory incident

The story starts in a high school computer lab, with blinking lights that felt like Star Wars and a mouse he didn't yet know was called a mouse. He was one of three arts students in a class of science majors learning HTML and Pascal. Asked the difference between volatile and non-volatile memory, he gave a perfect definition of each, attached to the wrong one. The class laughed, and he seriously considered quitting.

Access was the other barrier. Students couldn't use the lab without a supervisor, and he had no computer at home, so practice time was scarce. In college the language became C, still without a laptop, and the class consensus was that C was hard, low-level, for embedded engineers only, and no way to start a career. Pointers in particular felt like black magic.

## Pointers, finally, without the dread

Then a first job asked him to write Go. What surprised him was that pointers suddenly made sense: a variable has an address, the address points to the value, and that's it. The concept hadn't changed; the surrounding language had stopped fighting him. If you've ever explained pointers to a junior, this part of the talk is worth hearing for how it lands from the learner's side.

## Why Go stuck

Namkat gives three reasons. First, simplicity as a design goal, which made the language approachable even though its way of doing things can look odd to people coming from object-oriented languages. Second, the origin story: Robert Griesemer, Rob Pike and Ken Thompson at Google, tired of long C++ build times, setting out to make something simple, readable and fast. He points to Rob Pike's 2015 talk on what the Go team did right and wrong as part of what drew him in. Third, batteries included: formatting, testing and an HTTP package in the standard toolchain, so you install Go and can start a local server without configuring anything.

His first Go project as a junior was an online ticketing system, with one week to learn the language before work started. Approaching it as which problem a language solves, rather than how scary its syntax looks, made the steep curve manageable. He later became a tech lead working in Go.

## Paying it forward

The future he describes is community work. Few developers in his area know Go, so he runs talks, workshops and meetups through the Central African Go community. He credits the Gophers he met online for answering questions on their own time, and recommends the Go community on X and the official Go Slack.

His takeaways are deliberately plain: perseverance, resourcefulness, consistency, lots of small projects, and people around you who pull you up.

## Who should watch

Early-career developers stuck between languages, mentors who want a reminder of what learning feels like without a laptop, and anyone organising a local Go group. Experienced Gophers won't learn new syntax here, but they might remember why they started.

## Related Conf42 talks

- [Miriah Peterson on learning Go when you don't know how to code](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go).
- [Mauricio Antunes on golings, a tool for beginners learning Go](https://www.conf42.com/Golang_2023_Mauricio_Antunes_golings_tool_beginners_learning).
- [Huseyin Babal's guide to Go development for beginners](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners).

[Watch Namkat Cedrick's talk](https://www.conf42.com/Golang_2025_Namkat_Cedrick_career_experience_journey)

[Watch the talk on YouTube](https://youtu.be/JAOAEGMVK9k).

## Watch the talk

[How Golang Changed My Life](https://www.conf42.com/Golang_2025_Namkat_Cedrick_career_experience_journey) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
