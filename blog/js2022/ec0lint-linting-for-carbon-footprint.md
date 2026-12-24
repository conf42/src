# A linter for your website's carbon footprint

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/ec0lint-linting-for-carbon-footprint

In short: Katarzyna Wojdalska (ec0lint) at Conf42 JavaScript 2022 on what a page view emits and how lighter libraries, WebP, WOFF2 and a linter cut it.

Your linter already nags you about unused variables. Katarzyna Wojdalska, co-founder and CEO of ec0lint, wants it to nag you about moment.js, PNGs and TTF fonts too, because each of them has a measurable carbon cost. At Conf42 JavaScript 2022 she walks through where the internet's emissions come from, how to estimate what one page view emits, and the frontend changes that shrink it, then shows ec0lint, the open-source ESLint- and Stylelint-style tool her team built to flag them.

## Where does a web page's CO2 come from?

Digital ecology, as she defines it, studies how digital systems and the natural environment depend on each other. It is explicitly not about using the internet less; it's about greener habits. Emissions come from three places: data centres (the cloud is a building that is powered and cooled around the clock; she cites them at 1% of world electricity use), the network that carries the data, and end devices. Her slides put the ICT industry at 4% of all greenhouse gases.

Then the number that frames the talk: 250,000 new web pages are published every day. On her slides, a page view generates 1.8 g of CO2, which adds up to 216 kg a year at 10,000 views a month - about the same as driving 900 km in a petrol car. The abstract quotes a heavier average (4.6 g per view), but the talk works with the lower figure.

## How do you estimate it?

She recommends the Website Carbon Calculator for its transparent method and walks through its formula. First visits are 25% of traffic and transfer the full page; returning visits are 75% and transfer about 2% of it thanks to caching. Multiply the weighted data by end-user traffic energy (0.81 kWh per GB) and by grid intensity (a global average of 442 g per kWh). The useful bit for engineers: the dominant term is page size, which is the thing you control.

## What actually moves the number?

Her slides come with per-asset figures, and they're the best part of the talk:

- **Libraries.** moment.js weighs 4.23 MB and 1.48 g of CO2; lodash 1.41 MB and 0.5 g; axios 0.44 MB and 0.16 g. Ask whether you need the library at all, or whether plain JavaScript or the built-in fetch does the job.
- **API calls.** Fewer calls, and cache on both the frontend and the backend.
- **Images.** The same image is 2,111 KB as PNG (6.05 g) and 200 KB as WebP (0.57 g), or 126 KB as SVG (0.26 g).
- **Video.** WebM.
- **Fonts.** System fonts beat hosted ones. WOFF2 beats WOFF beats TTF: Montserrat drops 69% just by changing the format. As Katarzyna Wojdalska said at Conf42 JavaScript 2022, "a user will not see the difference."
- **Colours.** Offer a dark mode; on OLED screens, darker pixels use less energy.
- **Hosting.** Check the data centre's power usage effectiveness (lower is better) and whether it runs on renewables. The Green Web Foundation keeps a directory.
- **Tracking.** Collect less user data. She cites USA Today, which loaded 91% faster after the EU introduced GDPR.

The payoff is not only carbon. Lighter pages save energy, load faster and help SEO, and her slides cite the statistic that 53% of users leave a site that takes longer than three seconds to load.

## ec0lint, the linter

Nobody remembers all of that, hence the tool. ec0lint pairs with ESLint for JavaScript, and ec0lint-style with Stylelint for CSS. It suggests changes such as replacing heavy library functions and validating font, image and video formats. Planned rules on her roadmap include video autoplay, lazy loading, dark mode control, a CO2 module, CI/CD reports and React, Angular and IDE plugins. Getting started is an npm install of ec0lint, ec0lint-style and the recommended config, an `npm init @ec0lint/config`, then `npx ec0lint .` and `npx ec0lint-style` on your CSS.

Her team's estimate is that ec0lint could cut emissions by up to 88%, based on comparing heavy websites with lighter ones. Applied to the 250,000 daily new sites, it turns 220 million petrol-car kilometres a year into 26 million. That is a projection, not a measurement, and she presents it as a goal.

## Who should watch

Frontend developers who want a concrete, numbers-first case for performance budgets, and teams that need a sustainability argument their product manager will accept. The habit tips at the start (emails, tabs, keeping a laptop six years instead of four) are a warm-up; skip ahead to the websites section if you're short on time. For more, she recommends Tom Greenwood's book Sustainable Web Design.

## Related Conf42 talks

- Neel Shah on [green, sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.
- Chris Ng on [tackling code quality with zero lint failures](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges) at Conf42 JavaScript 2023.

[Watch Katarzyna Wojdalska's talk](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites)

[Watch the talk on YouTube](https://youtu.be/mcQFnlSGEkE).

## Watch the talk

[Digital ecology - Can you mitigate the carbon footprint of websites?](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
