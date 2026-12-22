# Conf42 Golang 2022: inside the runtime, out to the edge

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/golang2022/golang-2022-roundup-runtime-tests-edges

In short: The Conf42 Golang 2022 roundup - 13 talks on slices and maps in memory, Go gotchas, testing and load testing, serverless, events, TinyGo and pure-Go p2p

[Conf42 Golang 2022](https://www.conf42.com/golang2022) went out online on March 31, 2022 with 13 talks in three tracks, from getting started to lessons learned. Most of them shared a stubborn habit: open the box. Speakers read the runtime to see where a slice's memory goes, wrote their own load tester when nothing fit, and took Go to places it isn't supposed to fit, from serverless functions to a microcontroller watering a plant.

All the talks are on the [event page](https://www.conf42.com/golang2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrDLKQOmnTsMndk0-xnwEuIM).

## What does Go actually do with my data?

[Jesus Espino](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels) of Mattermost put slices, maps and channels under a microscope: a map is metadata plus a set of buckets, a resize reserves a new chunk and migrates the data gradually instead of blocking, and reading the Go runtime source is less scary than its reputation. It pairs naturally with [Ranjan Mohan](https://www.conf42.com/Golang_2022_Ranjan_Mohan_best_practices) of Menlo Security, whose list of gotchas covered structs you assumed were copied, shorthand redeclaration that quietly shadows a variable, and slices that turn out to share the array you thought you'd left behind. Between the two talks you get the cause and the bug report.

[Kazuki Higashiguchi](https://www.conf42.com/Golang_2022_Kazuki_Higashiguchi_http_server_on_random_available_port) of Autify went one level down from HTTP: how a Go server binds a random available port and listens on it, and why knowing that internal behaviour helps you make better design decisions.

## Tests first, then load

[Francisco Daines](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101) of Walmart gave the testing 101 that experienced developers also need, starting from Kent Beck's observation that more stress means less testing, comparing a fast-feedback unit-heavy approach with one that favours integration tests, and admitting there is no rule of thumb for picking one.

[Adelina Simion and Andy Kuszyk](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) of Form3 explained why they wrote their own load tester. Their platform is asynchronous, built on queues, and the tools they tried didn't make that easy, so they built F1, which lets you write test scenarios in Go, and open sourced it. The demo used an SQS client to receive messages in the background of a scenario and stitched them together to see what happens when a test fails. Their reminder before any of it: put monitoring in place before you run the test, or you've just generated traffic.

## Microservices, serverless and workflows

[Herve Ah-Leung](https://www.conf42.com/Golang_2022_Herve_AhLeung_successful_microservices_architecture) of Smartnumbers told the migration story many teams will recognise: serverless functions in Scala with a cold start problem driven by language and package size, and Go as the answer. He credited the standard library and simple syntax for getting juniors productive fast, and named folder and package organisation as Go's real limitation.

[Savas Ziplies](https://www.conf42.com/Golang_2022_Savas_Ziplies_serverless) of elipZis showed how to deploy whole Go applications to AWS with AWS SAM and Docker instead of maintaining 50 or 100 single-purpose functions locally. His honest verdict on whether you should go serverless was that he couldn't decide for you: memory size costs money and forces optimisation, so try it. [Walter Demian Schroeder](https://www.conf42.com/Golang_2022_Walter_Demian_Schroeder_workflows) of Globant argued for workflow tools that compose existing microservices into a business process you can see and change at any moment, for business requirements that keep changing.

## Events, data and peers

[Tamimi](https://www.conf42.com/Golang_2022_Tamimi_eventdriven_playground) of Solace walked a gopher through an event-driven playground: publish and subscribe over a broker, a simple MQTT app with the Paho Go library, and the new Solace PubSub+ messaging API for Go. [Joe Karlsson](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications) of SingleStore gave a gentle introduction to data-intensive applications, where data rather than compute is the bottleneck, organised around reliability, scalability and maintainability, with SpongeBob SquarePants as the running metaphor.

[Akilan Selvacoumar](https://www.conf42.com/Golang_2022_Akilan_Selvacoumar_peernet_open_p2p) of Peernet presented a peer-to-peer file sharing protocol written purely in Go and cross platform, where every peer keeps its own blockchain to help decentralised search, and UDT makes UDP behave reliably enough for file transfer.

## Go, but small

[Liam Hampton](https://www.conf42.com/Golang_2022_Liam_Hampton_to_the_edge) of Microsoft had the most fun with TinyGo, a Go for microcontrollers with no new syntax to learn, written in Visual Studio Code with the TinyGo plugin. His home projects: a plant that waters itself at the press of a button while he's away, a letterbox that notices the post arriving, and a Lego wheel that spins for GitHub notifications. If you've ever wanted a reason to buy an Arduino, this is it.

## The future of work, and the sponsors

[Agnes Muthoni](https://www.conf42.com/Golang_2022_Agnes_Muthoni_future_of_work_andela) of Andela opened with remote-first hiring, describing a community of 175,000 technologists and a 96% placement rate, and how remote work opens global roles to developers in emerging markets.

[Andela](https://www.andela.com/) was the diamond sponsor. Gold sponsors were [Form3](https://www.form3.tech/), [Teleport](https://goteleport.com/), [Microsoft](https://www.microsoft.com/en-ie/), [Globant](https://bit.ly/3pYFWRA) and [Solace](https://solace.com/?utm_source=golang&utm_medium=referral&utm_content=website-banner-golang&utm_campaign=field_2022), with [Smartnumbers](https://hubs.ly/Q016xG910), [elipZis](https://elipzis.com) and [Autify](https://autify.com/?utm_campaign=conf42s&utm_source=conf42&utm_medium=conf42) as silver sponsors. Media partners included [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [AWS](https://aws.amazon.com/).

The full lineup is on the [Conf42 Golang 2022 page](https://www.conf42.com/golang2022). Four weeks later [Conf42 Cloud Native 2022](https://www.conf42.com/cloud2022) picked up the Kubernetes and serverless threads at much bigger scale.
