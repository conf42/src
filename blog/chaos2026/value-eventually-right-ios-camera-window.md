# The value that is eventually right: a camera bug your tests can't see

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/value-eventually-right-ios-camera-window

In short: Fuad Laguda (Sky) at Conf42 Chaos Engineering 2026 on a 112 ms window where iOS Safari reports the wrong camera size, and tests that read early.

Ask an iPhone for a portrait camera stream and, for a few milliseconds, it may tell you the stream is sideways. Four popular camera libraries passed their tests anyway, because every test waited until the answer was right. At Conf42 Chaos Engineering 2026, Fuad Laguda, speaking from Stirling, Scotland, follows one WebKit bug from his own scriptwriting app into the code of LiveKit, Shaka Player and hls.js, and ends with a test that would have caught it on the first run.

It starts as a debugging story and becomes a method: log timestamps instead of trusting what the API says, then stretch the suspicious window on purpose.

## What was actually wrong?

Fuad built a teleprompter into his own scriptwriting app, using `getUserMedia` to open the front camera at 1080 by 1920 on iOS Safari, then handing the stream to `MediaRecorder`. The recording came out sideways. Marking the constraint as `exact` changed nothing. On Android he got a 1088 by 1080 square. Asking for the wide shape gave him portrait. Three nights with an AI coding agent produced theories that kept drifting back to iOS 18, where Apple had fixed it.

He filed it with Apple as a WebKit bug. The next day it was relabelled a regression, three Apple engineers joined, and on 25 September another developer hit the same thing on iOS 27. His first lesson is to file the bug anyway: it costs nothing, and you may learn others share it.

## The measurement that explained it

He tested four widely used camera libraries in his app, and all four worked. That's the panic moment: only his code was broken. The AI agent wrote tests, they passed, and it concluded his theory was wrong. The question he now asks whenever a test passes is "What exactly did you test? What value did you read?"

So he put timestamps on every step. At 1,059 ms the camera was open and reported 1920x1080, the wide sensor shape. At 1,473 ms the first frame appeared and it reported 1080x1920, portrait. Other runs showed gaps of 112 ms and 139 ms. The reason: the sensor sits sideways, software rotates the picture, and until there is a picture to rotate the only size available is the sensor's. The promise resolves when the camera is ready, before the first frame exists. The four libraries passed because they waited for a frame. Fuad's code started recording when the camera said it was ready.

## Who else got bitten?

- **LiveKit**: an issue open for over a year, reported by three people, with video the wrong shape on phones. The code waited 10 ms before reading the size, which is exactly the middle line of Fuad's log, because the gap is 112 ms or more. Waiting longer doesn't fix it: the gap varies by phone, camera, requested size and load, and a longer fixed wait taxes every user. He sent his timing, an engineer changed it to wait for the first frame, and it was approved with the comment "Thank you for fixing this hack."
- **Shaka Player** (issue 10504): on Safari the video jumped back a few seconds after a quality switch. He logged every frame Safari actually showed, saw jumps between 1.9 and 7.1 seconds, and reproduced them with no library at all, so the problem was in Safari's engine and went to Apple separately. Shaka was also requesting the new video about two seconds too early, and an 18-line workaround made switching smooth eight times out of eight.
- **hls.js**: segment durations reported as 4.07, 2, 2.07 and 3.93 seconds when each segment was actually six, because a value was read before the thing it described had finished arriving.

## The fixes and the test

Fix one is to wait for the event rather than the clock: `requestVideoFrameCallback`, or `readyState` reaching 2. Fix two is a probe. Don't ask the camera its size; draw one frame into a 16-pixel square and check which corners are filled to see the real shape, and if there's no picture yet, return nothing instead of guessing. In his app he now asks for the wide shape, which is the sensor's natural one, waits for the first frame, measures it with the probe, and records from a canvas cut to that shape.

The test he proposes: read the value as soon as it exists, keep reading every frame for the first second with timestamps, and check whether it ever changed. The chaos version: fake the camera so it reports the wrong size for half a second, then run your real code against it. Code that waits for the event doesn't care how long the gap is. Code that sleeps or reads immediately breaks.

His rules for Monday: read early, wait for the event, believe the real thing over the report, and measure the gap before arguing about the delay. "A sleep that fixes a timing bug is a race you have not lost yet." The same pattern, he adds, applies to a service that says healthy before its cache is warm, a setting that loads a default first, or a late feature flag.

## Who should watch

Anyone who writes `await sleep(…)` in a test or a fix, anyone shipping camera or media features on mobile web, and maintainers who triage "can't reproduce" bugs. The bug report template he shares is worth stealing: device and version, requested versus received values as numbers, a bare test page, five-second repro steps, what was ruled out, and no suggested fix. The code is on GitHub as web-teleprompter under an MIT licence.

Related Conf42 talks: [A Timeout Is Not a Failed Action: Chaos Testing AI Agent Tool Calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool) by Arjun Garg of Intuit, and [Chaos Engineering Is Not Just Killing Pods](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) by Akbar Dizaji of Skedda, both at the same event.

[Watch Fuad Laguda's talk](https://www.conf42.com/Chaos_Engineering_2026_Fuad_Laguda_ios_test_window) from [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026).

[Watch the talk on YouTube](https://youtu.be/zsUMATwnAro).

## Watch the talk

[The value that is eventually right: a tenth-of-a-second window on iOS, and why every test that waits cannot see it](https://www.conf42.com/Chaos_Engineering_2026_Fuad_Laguda_ios_test_window) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
