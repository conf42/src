# A smart litter box is a lesson in event-driven JavaScript

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/iot-kitty-litter-box-johnny-five

In short: Joe Karlsson (MongoDB) at Conf42 JavaScript 2020 on building an IoT kitty litter box with Node.js, Johnny-Five, a Raspberry Pi and load cells

Hardware is just callbacks with a soldering iron. At Conf42 JavaScript 2020, [Joe Karlsson](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box), Developer Advocate at MongoDB, introduced the Internet of Things to JavaScript developers by way of the Internet of Toilets: a Raspberry Pi-powered litter box that weighs his cat on every visit and logs the time, built with Node.js and Johnny-Five. The argument underneath the jokes: IoT is event-driven, and so is Node.

## Why JavaScript for hardware?

His case has four parts. Plenty of people already do it: he cites a figure that 58% of IoT developers self-identify as Node.js developers. It's beginner-friendly: embedded work traditionally means C, C++ or now Rust and manual memory management, while JavaScript has a garbage collector. Updates are easy: instead of physically reflashing a device, a connected Raspberry Pi can `git pull` and `npm install`. And the model matches: a sensor detects an event and something happens, which is exactly how Node handles callbacks, promises and async/await.

"JavaScript and Nodejs core structure directly translates how we develop applications with hardware and sensors," Joe Karlsson said at Conf42 JavaScript 2020. He's upfront that memory management and other concerns may push some projects to other languages, but for a first project, use what you know. The two big libraries he names are Cylon.js and Johnny-Five; he uses Johnny-Five.

He also likes IoT for its silliest projects, the line between ridiculous and smart, and thinks developers are well placed to explore it as a kind of art. Then he checked the market and found well-reviewed smart litter boxes selling for up to $500, so maybe not so silly.

## How does the box work?

A mid-century-style cabinet hides a Raspberry Pi, a magnetic switch on the lid and load cells under a plywood pad, essentially an internet-connected bathroom scale.

- Lift the lid and the box enters maintenance mode, since cleaning or adding litter changes the weight.
- Close it and the box records a new base weight.
- When a cat-sized object (he can't rule out a raccoon) adds weight, it logs the cat's weight and a timestamp.
- When the cat leaves, the base weight resets and it waits for the next event.

The point is passive health tracking: weight over time and how often he goes, to spot drastic changes.

## What does the code look like?

The IoT hello world is blinking an LED. In Johnny-Five you create a board with the Raspberry Pi IO plugin, wait for its ready event, create an LED on a GPIO pin and call `blink`. The lid switch works the same way: open and close events flip the app's maintenance state.

The load cells were the hard part. He couldn't find a Node package for the ones he bought, but found a Python one. So Node's `child_process.spawn` runs a Python script that reads the weight every tenth of a second and prints it; Node receives each reading as data, parses the float and updates the current weight. He calls it a bit of a hack, and his favourite thing he learned on the project.

Data goes to MongoDB, which, he notes, is his employer, as time series: one document per day with an array of events (timestamp, weight, type: maintenance or bathroom), designed around how the dashboard reads it. When he added the door sensor later, he changed the schema going forward and ignored the old data, which took seconds.

## Where does he think IoT is heading?

Four predictions, offered so you can replay them in five years and laugh: more processing at the edge as devices get more powerful (his box already does some), JavaScript runtimes optimised for small hardware, more hardware support in the Node ecosystem (he hit that gap with the load cells), and power as the hard limit. "The batteries are and will continue to be the bottleneck," he said.

His advice for getting started: buy a Raspberry Pi for about $35, pick a dumb project, make an LED blink or build a plant moisture sensor, and search your way out of every wall you hit.

## Who should watch

JavaScript developers who have never touched hardware and want a friendly first look at Johnny-Five and a Raspberry Pi. It's light on depth and heavy on fun; if you already build with GPIO, the child-process trick for unsupported sensors is the bit to take away.

## Related Conf42 talks

- Joe Karlsson on [MongoDB schema design best practices](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design), at the same event.
- Renaldi Gondosubroto on [a custom canvas graphics library for sensor data](https://www.conf42.com/JavaScript_2020_Renaldi_Gondosubroto_custom_graphics_library), also at Conf42 JavaScript 2020.
- Antoinette Hodes on [IoT devices and saving toasters](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters).

[Watch Joe Karlsson's talk](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box)

[Watch the talk on YouTube](https://youtu.be/hVpgThAukUY).

## Watch the talk

[An Introduction To IoT (Internet of Toilets 🚽); Or How I Built an IoT Kitty Litter Box Using JavaScript](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
