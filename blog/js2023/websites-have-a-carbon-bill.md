# Your website has a carbon bill, and a linter can read it

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/websites-have-a-carbon-bill

In short: Julia Ziebinska (Akamai Technologies) at Conf42 JavaScript 2023 on measuring a site's CO2 per view and cutting it with ec0lint and lighter assets

Every page view costs a few grams of CO2, and the heaviest offenders are the boring things: a PNG that should be a WebP, a moment.js import, a font served as TTF. At Conf42 JavaScript 2023, Julia Ziebinska, a software engineer at Akamai Technologies and main developer of the open-source ec0lint, showed how to measure a site's footprint and argued that most of it can be cut at the point you write the code, not after launch.

She says up front that it is a less technical talk. It is a good primer.

## How does a website emit CO2 at all?

She follows a data packet through its life: stored in a data centre ("clouds are not just shadows in the sky"), carried by network infrastructure that is always powered, and rendered on a device that also had to be manufactured. Her headline figures: about 4% of all greenhouse gases come from the digital world, and the cloud was heading for 100 zettabytes of stored data by 2025.

For websites specifically, she cites an average of 1.8 g of CO2 per page view. At 10,000 views a month that sums to 216 kg a year, roughly the same as driving 900 km in a petrol car.

She also ran her usual ritual of testing the conference's own site in the Website Carbon Calculator. The Conf42 page came out dirtier than 94% of the pages tested, at almost 4 g per view, with the consolation that it runs on sustainable energy. Fair cop.

## Where does the formula come from?

The estimate follows the Sustainable Web Design methodology, popularised by Tom Greenwood's book of the same name. It only models data transfer, because the data centre and device stages are too hard to estimate per site. The inputs are page size, an energy figure of 0.81 kWh per GB transferred, a grid intensity of 442 g CO2 per kWh, and a split between first visits (everything downloaded) and returning visits (only 2% of the data, the rest cached). Page weight is the lever you control.

## Which choices actually move the number?

This is the practical core, and it reads like a performance checklist with a different scoreboard:

- **Libraries.** moment.js weighs 4.23 MB and costs 1.48 g CO2 in her table; lodash 0.5 g; jQuery 0.47 g; axios 0.16 g. Much of lodash and jQuery can be plain JavaScript, and the built-in `fetch` covers most HTTP client needs.
- **API calls.** Fewer of them, only the data you need, and cache locally instead of asking again.
- **Images.** The same picture as SVG is 126 KB (0.26 g); as PNG 2,111 KB (6.05 g); as TIFF 6,329 KB (18.13 g). SVG and WebP win.
- **Video.** Her advice is to skip it if you can, and use WebM if you can't.
- **Fonts.** System fonts first, then self-hosted, and WOFF2 over WOFF over TTF.
- **Colours.** A dark theme saves energy on OLED screens.
- **Hosting.** Pick hosts on renewable energy with a good PUE; The Green Web Foundation keeps a directory, and she names Seravo, S4 Hosting, Strato and Krystal Hosting.
- **Tracking.** Her sharpest example: USA Today's GDPR-compliant European copy, built without user data collection, was 91% lighter and faster.

The side benefits are the ones your product manager already cares about: faster loads, better SEO, and fewer lost users, with 53% abandoning a site that takes longer than 3 seconds.

## What does ec0lint do differently from Lighthouse?

Lighthouse audits a page that already exists. ec0lint is an ESLint-based linter (with ecolint-style for Stylelint) that flags the problems while you write: heavy libraries, font format and source, image and video formats, video autoplay, missing lazy loading, image resolution, background colour and dark mode. A CO2 module, a CI/CD report, React, Angular and TypeScript plugins, and editor plugins were on the roadmap at the time of the talk.

Her team's analysis says applying the Sustainable Web Design techniques can cut page size by up to 88% with no visible change for users. Extrapolated to 250,000 websites, that takes the equivalent of 220 million km of petrol driving down to 26 million.

She is modest about the scale of it. "We are aware that our tool is only a drop in the ocean of needs," Julia Ziebinska said at Conf42 JavaScript 2023, and asked for contributors and GitHub stars instead.

## The non-website advice

The first half covers personal digital habits: email (sending one averages about 4 g of CO2), spam filters, smaller attachments, keeping laptops six years instead of four (190 kg of CO2 saved per person), deleting unused apps. Her line for developers is the most relatable one: "You can be a nontypical programmer and close your tabs."

## Who should watch

Frontend developers who want a carbon angle to put next to their performance budget, and anyone who needs ammunition to delete moment.js. The libraries and image tables alone are worth the time.

## Related Conf42 talks

- Katarzyna Wojdalska on [digital ecology and the carbon footprint of websites](https://www.conf42.com/JavaScript_2022_Katarzyna_Wojdalska_digital_ecology_mitigate_carbon_footprint_websites) at Conf42 JavaScript 2022.
- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.

[Watch Julia Ziebinska's talk](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions)

[Watch the talk on YouTube](https://youtu.be/jhzJOXohIks).

## Watch the talk

[Building a Better Web: The Role of Frontend Code and Resource Optimization in Reducing Carbon Emissions](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
