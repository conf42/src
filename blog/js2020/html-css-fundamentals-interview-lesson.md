# The candidate who skipped React got the job

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/html-css-fundamentals-interview-lesson

In short: Colby Fayock (Element 84) at Conf42 JavaScript 2020 on why HTML and CSS fundamentals beat framework-first habits for SEO, accessibility and simplicity

Two junior developers get the same 45-minute coding challenge: turn a mockup into a web page. One reaches for React and spends the interview fighting script tags, Babel and `createElement`. The other writes semantic HTML, adds Flexbox, and spends the last 15 minutes explaining his choices. At Conf42 JavaScript 2020, [Colby Fayock](https://www.conf42.com/JavaScript_2020_Colby_Fayock_building_fundamentals), Front End Developer at Element 84, uses that story to argue that understanding HTML and CSS properly is what levels you up, and that it pays off three ways: SEO, accessibility and simpler code.

"Everyone stop what you're doing and put down the Javascript," Colby Fayock said at Conf42 JavaScript 2020, opening the talk. He isn't anti-framework. He is against reaching for one before you understand what it compiles to.

## Is the interview story real?

Only slightly exaggerated, he says. He has sat through interviews watching candidates struggle with exactly this, and it isn't unique to React; any framework does it when the candidate wants to impress with the newest tools under time pressure. A more experienced React developer might not have hit the same walls, but the person who knew the platform got further with less.

## Your framework is still writing HTML and CSS

JSX compiles down to HTML, and CSS-in-JS or Sass compile down to CSS. The only difference is how it's served. That makes the platform's quirks your problem too. Two he shows: the browser silently fixes invalid HTML, so a `div` inside a `p` gets pulled out and the paragraph's styles stop cascading to it; and vertical padding in CSS is relative to the element's width, which gives you the old height-zero, padding-percentage trick for background images that keep their aspect ratio.

## SEO is mostly tags you already have

His own site gets most of its traffic from organic search, and his advice is the low-effort kind: a logical heading outline from h1 to h6 instead of h1 everywhere, `alt` text on images, descriptive link text instead of a dozen read-more links, and a `title` tag that changes per page, since that's what shows in Google results.

## Accessibility uses the same habits

The same semantic HTML helps screen readers jump through a page by its headings and describe images through their `alt` text. He cites the World Health Organization's estimate that 15% of the world's population has some form of disability. Applied to the 2,400 visitors his own site had that year, that would be over 360 people.

"Each of us as developers, are responsible for how our creations are being used," he said. The practical list: use real list elements for navigation (set `list-style` to none and you're back where the div was), and use real buttons. A `button` gives you a pointer cursor, keyboard focus and Enter for free, and inside a form it submits the form without a custom handler. A `div` gives you none of that.

## Can CSS replace that JavaScript?

Often. His examples:

- `datalist` for a basic autocomplete on an input.
- A loading shimmer from a CSS gradient and animation, as a reusable class.
- The `:checked` state of an input for UI that only needs state to change styling.
- Responsive headings with a font size of 10vw, plus media queries if it gets too small.

He isn't against complex tools for learning; rebuilding your blog with a pile of them is a fine low-risk way to learn them (he lost count of his own rebuilds). For client or company work, ask what the extra JavaScript costs the browser and how much time it really saves.

The fun part is pure-CSS CodePen work: a pen that turns any uploaded image into a cake you can cut, a CSS-only collector's cabinet, a coronavirus-clicking game with no JavaScript, and his own six-year-old recreation of the Alien title sequence, which he built instead of watching the film. He still hasn't seen it. He also points at CSS Houdini as the next step.

## Who should watch

Juniors and bootcamp graduates heading into front-end interviews, and framework-first developers who have never had to think about what the browser does with their markup. Senior front-end folks will know most of it, but the interview story is worth passing along to your next hire.

## Related Conf42 talks

- Austin Gil on [super-powered HTML forms](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms).
- Kilian Valkhof on [features moving into CSS and HTML](https://www.conf42.com/JavaScript_2023_Kilian_Valkhof_moving_features_css_html).
- Taslan A. Graham on [web accessibility testing with Playwright and axe-core](https://www.conf42.com/JavaScript_2023_Taslan_A_Graham_web_accessibility_testing_playwrightjs_axecore).

[Watch Colby Fayock's talk](https://www.conf42.com/JavaScript_2020_Colby_Fayock_building_fundamentals)

[Watch the talk on YouTube](https://youtu.be/nn-4BzMd0Eg).

## Watch the talk

[Put Down Javascript - How Building Fundamentals Will Help You Level Up](https://www.conf42.com/JavaScript_2020_Colby_Fayock_building_fundamentals) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
