# The Node.js event loop, told as a fairy tale with dragons

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/nodejs-event-loop-as-a-fairy-tale

In short: Lorenzo Pieri (Birdie) at Conf42 JavaScript 2023 on the Node.js event loop as a fairy tale, and why four phases are all you need to reason about

Somewhere in a server far, far away, the Blocking Dragons roam. At Conf42 JavaScript 2023, Lorenzo Pieri, a full-stack engineer at Birdie (his own title is full stack wizard), explains the Node.js event loop as a fairy tale, then drops the metaphor and boils the loop down to the handful of phases you actually need to reason about. It is billed as an introductory talk, and it is a good first one.

## Once upon a time, threads

The story starts with the Knights of the Thread, who came from kingdoms such as Javadom and Pythonville to fight the dragons that block your code. Each kingdom had its own magic: POSIX threads in one kingdom, the NIO order in Javadom, a scroll called asyncio in Pythonville. Then word spread of the Lands of Promise (the pun is intended), where nothing blocks, because everything works out eventually. Pieri flags *eventually* as the important word.

The Lands of Promise have one rule above all, which Lorenzo Pieri said at Conf42 JavaScript 2023 as "you shall not block the thread". The main thread is a single-thread castle at the centre of the land, home to Sir Call Stack, valiant knight of asynchrony who sorts every task into its queue, and the fairy who runs the event loop.

## Where does the heavy work go?

The loop is the heart of each village, the market square where tasks meet and do their synchronous business. A task carrying something heavy knows it can't just stand in the square and block it. It leaves through the Desert of Asynchrony to the Forest of libuv, where elves of the thread pool spawn threads (a limited number of them) to do the heavy work. With their callbacks done, tasks walk back to town and rejoin the queue, and Sir Call Stack applies their results.

The moral, aimed at anyone writing Node.js services: don't fear the dragons, but never underestimate them. One careless synchronous call in the wrong place and the whole village waits.

## The real phases, then the useful ones

Then the fairy tale gives way to the docs. The loop has six phases:

- **Timers**: callbacks from setTimeout and setInterval whose time has come.
- **Pending callbacks**: I/O callbacks deferred from the previous cycle.
- **Idle, prepare**: internal housekeeping only.
- **Poll**: retrieve new I/O events and run their callbacks. This is where the loop spends most of its time, waiting when there is nothing to do.
- **Check**: setImmediate callbacks.
- **Close callbacks**: for example a socket closed abruptly.

His practical advice is to ignore two of them. Idle and prepare are internal, and by the time close callbacks matter you are on your way out of the program. That leaves timers, callbacks, poll and check, and the picture he wants you to keep is not a neat circle but a back-and-forth: after each phase, process.nextTick callbacks and promise microtasks run before the loop moves on. Know which phase you are in, and you can predict ordering.

He skips the heap and call-stack diagrams on purpose. Picture a tavern: the heap is where the mead is stored, the call stack is the people at the bar, the calls are the orders. As long as everyone gets the mead they ordered, nobody cares about the cellar.

## The quiz

The talk closes with an exercise: setTimeout with zero delay, setInterval, process.nextTick, setImmediate and console.log are queued in a script. Which runs first? The boring one, console.log, because, in Pieri's words, "console log is a synchronous operation which never gets inside the loop whatsoever". Work out the order of the other four yourself; that is the point of the exercise.

## Who should watch

Juniors who have been told not to block the event loop and would like to know what that means, and anyone who has to explain it to them. Seniors will find no new facts, but they may steal the tavern analogy. The simplification is deliberate: the thread-pool story stands in for all async work, which is a fine mental model for a first pass.

## Related Conf42 talks

- Allon Mureinik on [preventing DoS attacks in your Node.js application](https://www.conf42.com/JavaScript_2024_Allon_Mureinik_4_dosattacks_nodejs_prevention) at Conf42 JavaScript 2024, where the event loop is the target.
- Muhammad Yasir Rafique on [taming memory leaks in Node.js](https://www.conf42.com/JavaScript_2024_Muhammad_Yasir_Rafique_42_memoryleaks_nodejs_diagnostics).
- Shai Almog on [debugging Node.js applications in production](https://www.conf42.com/JavaScript_2021_Shai_Almog_Debug_NodeJS_Lightrun) at Conf42 JavaScript 2021.

[Watch Lorenzo Pieri's talk](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale)

[Watch the talk on YouTube](https://youtu.be/-JJouHaovP8).

## Watch the talk

[The Node.js Eventloop Fairytale](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
