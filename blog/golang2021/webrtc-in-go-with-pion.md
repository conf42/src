# WebRTC is a networking toolkit, not just video calls, and Go has Pion

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/webrtc-in-go-with-pion

In short: Sean Dubois (Apple) at Conf42 Golang 2021 on what WebRTC solves (NAT traversal, congestion control, head-of-line blocking) and building with Pion in Go

Most engineers file WebRTC under browser video calls and never look again. At Conf42 Golang 2021, Sean Dubois, a developer who works on the Pion project, made the case that it is really a general-purpose, always-encrypted peer-to-peer transport, and that [Pion turns it into a plain Go API](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) you can use for robots, cloud gaming, file transfer and censorship circumvention.

Pion is an open source collective for real-time communication in Go, driven by individuals rather than a single company. His abstract put its size at the time at 7k GitHub stars. The talk is a tour: who builds with it, what WebRTC actually solves, a few lines of API, and a gallery of projects.

## What does WebRTC give you?

An end-to-end secure connection between two peers, with no optional mode: if you use WebRTC, the connection is encrypted. Over it you can send any number of audio and video tracks, and binary data that can be lossy and unordered if you want it to be. Sean Dubois said at Conf42 Golang 2021: "If you think if you're building a real time system like a video game, you don't care these, the player was 2 seconds ago."

He also pitches it as a cross-language channel: a Go process and a Python, TypeScript or Java one can exchange data directly, with no pub/sub broker or HTTP layer in between.

## Which problems does it solve that you didn't know were solvable?

- **NAT traversal.** Every outbound packet opens a temporary hole in your NAT so the server can reply. A STUN server tells you your public IP and that hole, which you can share with another peer, so two machines with no public IP on different networks can connect. He calls it an automatic port forward.
- **Staying connected on the move.** ICE restart measures connection quality and switches routes on the fly, Wi-Fi to cellular, and unlike transport-level tricks, your application knows it happened and can, say, drop video quality on a metered link.
- **Congestion control.** Measuring bandwidth once is meaningless: his example measures 50 megabits a second, then other users at different hops eat into it. Receiver feedback (packets received, packets lost, delay) lets the sender keep adjusting bitrate.
- **Head-of-line blocking.** With TCP, message one must arrive before message two. In WebRTC you choose per message: telemetry can be sent with max retransmits of zero so new data flows unblocked, while important data is resent until acknowledged.
- **Existing protocols.** WebRTC bundles RTP, RTCP and SRTP, so it plugs into existing VoIP systems and can even bring in a plain old telephone call.

## How much Go does a connection take?

Peers first exchange metadata (where they are, which codecs they support), known as signaling. The caller creates a peer connection and an offer, sends it, and sets the remote description from the answer; he counts six lines of code per side. After that, create data channels (he recalls a limit of about 65,000), each with its own lifetime and priority settings, send hello world when one opens, and print messages in the other side's handler. The same Go code compiles to WebAssembly and runs in the browser.

Video is a track you write media into. His demo reads an IVF file, a container of raw media frames, frame by frame onto the connection, and WebRTC handles bandwidth estimation and loss.

## What are people building with it?

The list is the fun part:

- Formant's agent on a Boston Dynamics Spot, driven from a browser with audio and video streamed back.
- Headroom's conferencing, with raised-hand detection, speech to text and eye-contact measurement.
- Piepackr, multiplayer NES and Game Boy games in the browser, the couch-co-op experience over the network.
- Neko, a shared remote browser for watching a movie or browsing with a friend; CloudMorph, open source cloud gaming running Diablo II and StarCraft.
- Snowflake, Tor's censorship-circumvention transport, which is hard to block because it looks like all the other conferencing traffic.
- Webwormhole for file transfer, a terminal shared to a browser without a central server, ASCII video calls in a terminal, security cameras that get mandatory encryption and NAT traversal, and a VR theatre that staged Shakespeare.

His wish list includes a project to connect two hosts or containers directly, multi-cloud, with no central relay.

## Who should watch

Go developers building anything real-time or peer-to-peer, and anyone who has stood up a relay server only because two machines couldn't reach each other. You won't leave able to implement congestion control, but you will know it exists and where to start: the Pion community's book, WebRTC for the Curious, and the awesome-pion list on GitHub.

## Related Conf42 talks

- Akilan Selvacoumar on [Peernet, an open peer-to-peer network](https://www.conf42.com/Golang_2022_Akilan_Selvacoumar_peernet_open_p2p) at Conf42 Golang 2022.
- Piyush Verma on [Go concurrency primitives](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives) at Conf42 Golang 2021.
- Sandeep Bhat on [a custom load balancer with Envoy](https://www.conf42.com/Golang_2024_Sandeep_Bhat_custom_load_balancer_envoy) at Conf42 Golang 2024.

[Watch Sean Dubois's talk](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power)

[Watch the talk on YouTube](https://youtu.be/4kdU9_a-gII).

## Watch the talk

[WebRTC: The secret power you didn't know Go has](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
