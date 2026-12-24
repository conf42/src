# Your app's carbon footprint starts on the iPhone battery screen

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/devs-carbon-footprint-starts-at-battery-screen

In short: Manuel Carrasco Molina (StuFF mc) at Conf42 Mobile 2022 on what developers and their companies can do about CO2, from battery drain to flights

Manuel Carrasco Molina has been writing software for 24 years and building for the iPhone since 2008, and at Conf42 Mobile 2022 he used his slot for something other than SwiftUI: a call for developers to treat CO2 as a technical concern. His argument is that every developer has two levers, the code and the company, and that both are bigger than they look.

Be warned, this is not a green-software benchmarking talk. Carrasco Molina describes himself as a political (h)activist: ten years with the Green party in Germany, local and regional council seats, and a sideline filming climate protests. About half the talk is activism; the other half is a checklist an iOS team can act on the same week.

## Why bring climate into a mobile conference?

He opens with the curve everyone has seen: warming at roughly 1.2 degrees, with 1.5 as the line to hold. Then he gets local. The lignite pit a few kilometres from his home, which he calls the biggest polluter in Germany, produces as much CO2 every year as New Zealand. Next to it, what is left of the Hambach forest, saved by years of protest. His point: activists and politicians move these decisions, and Germany's coal exit discussion moved from 2045 to 2030 because people pushed.

He does not ask anyone to go vegan tomorrow. He took years himself, through pescatarian and vegetarian stages, before going vegan.

## What can you change in the code?

This is the part iOS developers will bookmark.

**Look at the battery list.** Settings, then Battery, is where users go when their phone dies early, and you do not want your app on it. His example is the Tagesschau news app, which had drained 27% of his battery in only 18 minutes of use. Something in there was working far harder than the user. He wants developers to profile energy in Xcode, where his example shows an app hitting location 30% of the time, and wants users to report hungry apps to their developers.

**Keep it small.** Open the network inspector and you will probably find a 4 MB picture that could be 600 KB. Question the 100 MB video on the front page, and never autoplay it, which is bad for the planet and for the user.

**Respect OLED.** A dark pixel on an OLED screen is a pixel that is switched off, so dark mode saves real energy on every iPhone since the X.

**Ship less often.** He turned off automatic app updates, partly to avoid the apps that ship a new build every two-week sprint whether you need it or not, and partly because each manual update reminds him to delete apps he never opens.

## And the company?

Run on 100% renewable energy, ideally from your own solar panels, otherwise from a pure renewable provider, not a mixed utility that also digs coal. He credits Apple for going carbon neutral and says it is not enough: he wants companies to aim for 200% renewable and carbon negative, as Ecosia does. Ecosia is also his search engine tip: founded by Christian Kroll, built on Bing results, and putting 80% of its profits into planting trees.

The rest of the list is office culture: vegan catering, bulk breakfast cereal in 10 kg packages, ceramic cups, reusable pizza packaging. And remote work: his company was moving into an office for 35 people with 70 employees. When you do commute, walk, bike or take the train, an EV is the worst acceptable case. He stopped flying in 2018 and took the train all day to iOSDevUK in Wales.

His closing ask is about what we build. Carrasco Molina said at Conf42 Mobile 2022: "Make an app that does good for the world, not just the next useless app."

## Who should watch?

Mobile developers who want a concrete energy checklist, and engineering leads who set office, travel and hosting policy. If you came for measured carbon numbers per API call, this is the wrong talk; it is a wake-up call with practical tips attached.

## Related Conf42 talks

- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.
- Denis Ermakov on [coding for sustainable development](https://www.conf42.com/DevOps_2025_Denis_Ermakov_coding_sustainable_development) at Conf42 DevOps 2025.

[Watch Manuel Carrasco Molina's talk](https://www.conf42.com/Mobile_2022_Manuel_Carrasco_Molina_how_devs_can_save_future_generations)

[Watch the talk on YouTube](https://youtu.be/DWg5iKLywZA).

## Watch the talk

[How Devs can save the future generations](https://www.conf42.com/Mobile_2022_Manuel_Carrasco_Molina_how_devs_can_save_future_generations) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
