# Accessibility programs fail on two things, attitude and expertise

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/accessibility-fails-on-attitude-and-expertise

In short: Cam Beaudoin (Accelerated Accessibility) at Conf42 Site Reliability Engineering 2023 on building an accessibility program that pays off for the business

Imagine being a developer handed a spreadsheet with 800 accessibility defects and no plan for fixing them. At Conf42 Site Reliability Engineering 2023, Cam Beaudoin, owner of Accelerated Accessibility, used that scene from his IBM consulting days to open a talk on building accessibility programs that don't waste time and money, and on why disability inclusion is a business case rather than charity.

This is the one talk at the event that isn't about systems. It is about people, which is the point he makes in his first story.

## Why does accessibility start with a handshake?

Beaudoin came to accessibility as a junior developer at IBM in Toronto, assigned to fix defects for a banking client. He read the Web Content Accessibility Guidelines (WCAG, about an inch thick when printed) and started fixing bugs without ever meeting a user who would benefit. Then Tom, a blind colleague who travelled between IBM offices teaching accessibility, arrived. Beaudoin's boss walked up, said hello and stuck out his hand, and Tom had no way of knowing it was there. Beaudoin went back to his desk and searched YouTube for how to shake hands with a blind person. (The answer: ask "can I shake your hand?")

His lesson is that the discomfort around the word disability, and the fear of saying the wrong thing, is what produces unconscious bias and exclusion. It is fine to ask, to be wrong and to learn.

## What does the framework look like?

From his IBM work and conversations with chief accessibility officers at the CSUN Assistive Technology Conference, he built what he calls the Accelerated 180 framework, aimed at getting a program started in as little as eight weeks:

- **Know your current situation.** Which laws apply: AODA in Ontario, the Accessible Canada Act, Section 508 and the ADA in the US. Run a maturity model assessment of every part of the business, and anchor the work in your DEI initiative.
- **Define the destination.** Decide early what stakeholders and executives need reported, build a coalition of allies, and secure buy-in before the formal executive presentation.
- **Be realistic about time.** He plans six to 18 months for a rollout, and accessibility work is never done.
- **Pick one measurable outcome.** Not a vague goal of making the whole organisation accessible, but something like adding automated accessibility checks to the CI/CD pipeline and cutting the defect count from 300 to 80 in six months.

Large organisations often use a hub-and-spoke model, with a central accessibility team lending experts to projects. Smaller ones can start with one to three champions who consult across HR, development and procurement.

## What happens when you skip it?

His cautionary tale is Target. In 2006 the National Federation of the Blind filed suit over thousands of access barriers on the website, where blind users with screen readers could not even complete checkout, and the case became a $6 million settlement. Target's response was a real program rather than a panic audit. Today it commits to WCAG, works with advocacy groups, runs an accessibility centre of excellence and speaks at CSUN about its progress.

## Why do programs fail?

"Number one is attitude, number two is expertise," Cam Beaudoin said at Conf42 Site Reliability Engineering 2023. The attitude side is familiar to anyone who has shipped software: it's boring, it's extra work, and the developer was only following a design that wasn't accessible to begin with. He reframes it around fairness, better code (following the HTML standard properly, and not making buttons out of divs, solves most problems) and our future selves, since age brings disabilities to almost everyone. The expertise side means knowledge bases, clear owners and, above all, involving people with disabilities in testing your products.

Intuit is his scale example: it went from three people caring about accessibility to more than 1,200 accessibility champions, with gates in its release processes and guidance built into its design system and content rules. It still isn't perfect; a deaf intern pointed out the onboarding videos had no captions, and they got fixed.

## Where is the business case?

His numbers: the US Office of Disability Employment Policy ranks people with disabilities as the third largest market segment in the US, he puts the discretionary income of working-age people with disabilities at $21 billion, and one in seven people worldwide has a disability, according to the World Health Organization. Selling to government, higher education and many large companies requires a VPAT (Voluntary Product Accessibility Template). Microsoft is his headline case: its AI for Accessibility program was a $25 million, five-year investment, and the Xbox Adaptive Controller came from an employee, Bryce Johnson.

## Who should watch

Engineering managers who own a product's front end, SREs whose pipelines could carry accessibility checks, and anyone who has to make the case for accessibility to leadership. It is a business and culture talk with no code or tooling walkthroughs.

## Related Conf42 talks

- Taslan A Graham on [web accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore) at Conf42 JavaScript 2023.
- Erissa Duvall on [accessibility testing 101](https://www.conf42.com/Kube_Native_2023_Erissa_Duvall_accessibility_testing_101) at Conf42 Kube Native 2023.
- Gian Wild on [why accessibility is easier than you think](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than) at Conf42 JavaScript 2025.

[Watch Cam Beaudoin's talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Cam_Beaudoin_disability_inclusion_revolution)

[Watch the talk on YouTube](https://youtu.be/nVjl4Y0h03k).

## Watch the talk

[The Disability Inclusion Revolution - It’s a Smart Business Conversation](https://www.conf42.com/Site_Reliability_Engineering_2023_Cam_Beaudoin_disability_inclusion_revolution) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
