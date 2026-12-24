# Chet Gupta, the ChatGPT candidate who beat the interview rubric

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/chet-gupta-passed-the-technical-screen

In short: Daniel Pries at Conf42 Prompt Engineering 2024 on running interview questions through ChatGPT, and what fraud-proof technical hiring needs instead.

Somewhere in the middle of a technical screen, the candidate's audio dropped, he typed "I can't hear you", and Daniel Pries heard the keyboard clicks through the microphone that supposedly wasn't working. The person on camera was mouthing someone else's answers. At Conf42 Prompt Engineering 2024, [Daniel Pries](https://www.conf42.com/Prompt_Engineering_2024_Daniel_Pries_chatgpt_hiring_trick), an engineering manager with 20+ years in engineering, told how that interview led him to build a fake candidate out of ChatGPT, run it through his own hiring process, and discover the model sometimes knew the material better than the answer key.

It's the most entertaining talk of the event, and the lessons apply to any process built on questions with a right answer.

## Why was hiring broken before AI arrived?

He sets the scene with data. From February 2019 to February 2020, before the US shut down for COVID-19, applications across all industries fell 47%: the Great Resignation. At the same time Microsoft, Apple and Alphabet grew by thousands or tens of thousands of staff between 2019 and 2022, all from the same talent pool. Recruiting had been digitised to cope: automated resume screening, scheduling, chatbots and automated coding tests.

Then add fraud: stand-in voices, candidates reading questions off screen, and new hires who on day one are not the person who interviewed. "If you're not cheating, you're not trying," Daniel Pries said at Conf42 Prompt Engineering 2024, describing how plenty of job seekers saw it.

## How did Chet Gupta come about?

Pries had already been arguing that the automated code assessments tested puzzle-solving (Mensa-level puzzles you could crack with for loops) rather than code quality, maintainability or complexity. In 2022 he asked whether anyone had tried the questions on Copilot or ChatGPT. Crickets. Once GPT-3.5 went public in late 2022, he ran them himself, and a bunch could be solved easily, which meant retiring them and writing new ones.

The candidate was born over a late-night drink at a conference in snowy Ohio, sketched on a napkin with a fellow speaker: Chet Gupta, a play on ChatGPT. A fake LinkedIn profile turned out to be frowned upon, so they stuck to DALL-E headshots (which came back full of stubble, glasses and assumptions about who engineers are, an unplanned lesson in model bias), the coding tests, the technical screen and the competency-based interview. Crucially, they brought talent acquisition in early rather than ambushing them.

## How well did ChatGPT interview?

Uncomfortably well:

- **Competency questions.** Asked about a team facing challenges, Chet produced a textbook situation-task-action-result answer: communication across time zones, a poorly documented third-party API, then daily stand-ups, Jira or Trello, and pairing. You can read it as excellent or as Chet inventing Agile; either way it scores.
- **Algorithms.** A retired question, checking whether a string's parentheses are balanced in Java, got a stack-based solution. The rubric used an integer counter instead, cheaper on memory, but both are good enough answers.
- **Data structures.** Explaining Java's ConcurrentHashMap, Chet covered per-bucket locking and then volunteered the performance trade-off of the locking, the kind of judgement interviewers look for. Its answer clashed with the rubric on locking, so Pries researched it, and the model was closer to right than the rubric.

"Our candidates were better at development and being a better gatekeeper than we were for engineers," he said. Several questions took longer to type than for ChatGPT to answer, leaving a candidate time to add the ums and pauses that make a read-out answer sound human.

## What changed afterwards?

The organisation trained interviewers to spot cheating, cut ties with a sourcing vendor that turned out to be sending fraudulent candidates, and confronted the testing vendor. Their advice was to proctor the tests, which nobody can do at hundreds of interviews a year without pulling the best engineers off real work. His verdict on the toolchain: "Our adaptive testing is no longer an effective litmus because you're just one prompt away from being able to get a well reasoned answer."

The fixes are social rather than technical: cameras on, and his favourite trick, holding up a Post-it with an instruction for the candidate to read and act on, or asking them to look left or right, to check who is really seeing the screen. Hiring managers can also drop a test when it doesn't fit the role.

His closing rules are humane: assume positive intent, remember that just because it can be automated doesn't mean it should be, lead with empathy for the people who spent years rolling out those tools, bring talent acquisition along, and seek a win for everyone. The person you hire will spend about 1,800 hours a year with your team.

## Who should watch

Every engineering manager who interviews, and the recruiters they work with. Bring your own question bank and plan to retire some of it.

## Related Conf42 talks

- [Sudeep Shanubhog](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sudeep_Shanubhog_revolutionizing_recruitment_leveraging) on AI in recruitment at Conf42 SRE 2025.
- [Zeeshan Khan](https://www.conf42.com/Database_DevOps_2026_Zeeshan_Khan_vectors_recruiting_semantic) on semantic search with vectors for recruiting at Conf42 Database DevOps 2026.
- [Marina Goplacheva](https://www.conf42.com/Prompt_Engineering_2024_Marina_Goplacheva_hrtech_conversationalai_intelligent) of Sberbank on conversational AI for HR, from the same event.

[Watch the talk on YouTube](https://youtu.be/pBtC1pL7fk8).

## Watch the talk

[How you can trick your company into hiring ChatGPT](https://www.conf42.com/Prompt_Engineering_2024_Daniel_Pries_chatgpt_hiring_trick) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
