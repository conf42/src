# From LAMP to headless, a short history of the CMS

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/wordpress-to-headless-cms-and-jamstack

In short: Juan Felipe Gomez (Make it Real) at Conf42 JavaScript 2023 on how the CMS went from static pages to WordPress to headless and the Jamstack

The web started static, got dynamic with WordPress, and then went static again with an API behind it. At Conf42 JavaScript 2023, Juan Felipe Gomez, Full-stack Developer at Make it Real, traces that loop in a compact history of the content management system, ending with headless CMSs, the Jamstack and where to go to start building one.

It is a short talk and an introduction, not an advanced session. Gomez, speaking from Medellin, Colombia, flags it up front: "this is my first time as a speaker". If you already run Next.js on top of a headless CMS, this is the backstory; if you are a developer who keeps hearing about headless in meetings, it is a tidy short primer.

## Why did the CMS exist in the first place?

The early web was static pages with no database queries behind them, which made them cheap and fast. By the mid-1990s sites needed frequent updates and the first, proprietary and closed-source, CMS products appeared. The early 2000s brought open source alternatives such as WordPress, Drupal and Joomla, growing up alongside the LAMP stack (Linux, Apache, MySQL and PHP, Python or Perl). That pairing kicked off the era of monolithic web development: dynamic pages assembled from database queries per visitor, and static sites faded out.

The point of all of it, in Gomez's framing, was handing the keyboard to non-technical people. His example is an amateur food blogger: in the early web they would need HTML skills or a developer; with a CMS they publish in a few clicks from an admin panel. He credits that accessibility with a richer and more diverse web.

## What broke the monolith?

Phones. A monolithic CMS renders HTML for one kind of client, so mobile often meant a second, simplified version of the site. Smart TVs, gaming consoles, voice assistants like Alexa and IoT devices made it worse, and the need for omnichannel delivery became obvious.

The answer was the headless CMS: cut the presentation layer (the head) off the back end and serve content through an API, so a smartwatch and a website read the same source. To a visitor, nothing looks different. To a developer, content becomes a service you consume, and the front end is no longer tied to the CMS's templating, so React or Vue is fair game.

## So what is the Jamstack, exactly?

Gomez is careful here: Jamstack is not a specific set of technologies but a name for a set of widely used architectural practices. J is JavaScript, with your choice of React, Svelte, Angular or Vue. A is APIs, the services you call, such as Auth0, Cloudinary, Stripe, or WordPress itself, now demoted to one service among several. M is markup, prebuilt by a static site generator.

His sharpest observation is about where the effort went: for years it was all back end, and now there is a modular stack on the client side, moving away from the monolith towards something closer to microservices. He lists the claimed advantages as better performance, higher security, easier scaling and a better developer experience, though the talk asserts these rather than measuring them.

## Where should you start?

The closing section is a resource tour. Vercel's template gallery, filtered to CMS, gives deployed demos with their repositories, and Gomez is a fan of learning that way: "I'm one of the person that thinks that one of the better ways to learn is reading others people's code". Next.js Learn has a 16-chapter Next.js course plus a React foundations course and guides such as e-commerce with Next.js and Shopify and headless WordPress with Next.js. Netlify's integrations page rounds out the list.

## Who should watch

Junior developers and anyone who needs the CMS-to-Jamstack story in one sitting. Experienced Jamstack builders can skip it and pick one of the deeper talks below.

## Related Conf42 talks

- Colby Fayock on [scaling WordPress with Next.js](https://www.conf42.com/JavaScript_2021_Colby_Fayock_Scaling_WordPress_Nextjs) at Conf42 JavaScript 2021.
- Facundo Giuliani on [Incremental Static Regeneration](https://www.conf42.com/JavaScript_2021_Facundo_Giuliani_Incremental_Static_Regeneration) at Conf42 JavaScript 2021.
- Colby Fayock on [maps, React and the Jamstack](https://www.conf42.com/JavaScript_2020_Colby_Fayock_maps_impact_react_jamstack) at Conf42 JavaScript 2020.

[Watch Juan Felipe Gomez's talk](https://www.conf42.com/JavaScript_2023_Juan_Felipe_Gomez_cms_jamstack_innovation_web_dev)

[Watch the talk on YouTube](https://youtu.be/v8l2wwveOOI).

## Watch the talk

[CMS and JAMstack: A Tale of Innovation in Web Development](https://www.conf42.com/JavaScript_2023_Juan_Felipe_Gomez_cms_jamstack_innovation_web_dev) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
