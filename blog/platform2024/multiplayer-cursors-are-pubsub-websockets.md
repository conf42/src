# Every multiplayer cursor is pub/sub plus a WebSocket

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/platform2024/multiplayer-cursors-are-pubsub-websockets

In short: Vitor Norton (SuperViz) at Conf42 Platform Engineering 2024 on the code behind live cursors and presence: rooms, channels, pub/sub and WebSockets

Those little coloured cursors gliding across a Figma or Miro board look like magic, and the code underneath is surprisingly small. At Conf42 Platform Engineering 2024, Vitor Norton, Developer Advocate at SuperViz and a ten-time Microsoft MVP, takes a mouse-pointer component apart layer by layer: a room, a channel, a pub/sub event broker, and finally the WebSocket that makes it work across machines.

It is a beginner-friendly, code-on-screen talk. Norton says plainly that the snippets are for demonstration, not the source of Miro or Figma, which is the right framing: you come away knowing how the pattern works, not with a production library.

## What counts as a collaboration component?

Norton, who admits his whole brain lives in his productivity tools ("If I lose my account on notion, I'm dead," he said at Conf42 Platform Engineering 2024), starts with four examples:

- **Form elements** synced as people type, handy when a support agent fills a form with a customer on the phone.
- **Who-is-online** presence indicators.
- **Mouse pointers**, including following a colleague's cursor.
- **Contextual comments** pinned to any element of a page, even a 3D scene.

His bet is that any application shipped to the world without features like these is missing something.

## Rooms first, then pointers

The top-level API is a room: a group of participants sharing an ID, such as a meeting URL or a document. A room does nothing on its own. You construct a mouse-pointer component and add it to the room, optionally with conditions (the host might not see pointers, say). In React you would typically wrap the room as a provider.

Inside the pointer, there are three jobs:

1. **See when someone else moves.** Subscribe to a `mouse-moved` event on a channel, and in the callback set the stored x and y. It works much like `addEventListener` on an HTML element.
2. **Tell everyone where you are.** Listen to the document's own mouse-move event, wrap `clientX` and `clientY` in a position object, and publish it to the channel.
3. **Keep it smooth without flooding the wire.** Throttle with the browser's `requestAnimationFrame`, around 30 frames per second, so the pointer does not look laggy and you do not blow through rate limits by sending more data than needed.

## What is the channel, really?

This is where the talk earns its title. The channel is a real-time event broker added to the room, and you can open as many as you like: one for pointers, one for typing indicators, one for live locations.

Stripped down, it is a pub/sub with two methods over an events object. `subscribe(event, callback)` creates an empty array for the event name if it does not exist and pushes the callback onto it. `publish(event, data)` loops over that event's callbacks and calls each with the data. Norton relates it to the observer pattern, the same family of ideas behind Redux.

The catch: everything so far only works inside one browser tab. Pub/sub on its own has no idea there are other devices in the room.

## Why WebSockets and not HTTP?

The missing piece is a WebSocket, a persistent, bidirectional channel between client and server. With plain HTTP, every update means opening a connection, sending a request, reading the response and closing it. Doing that about 30 times a second per user is the kind of design that eventually takes your server down. A WebSocket opens once, carries messages both ways for the life of the page, and closes when you leave, giving the low latency that games, live updates and stock tickers need.

## Where you have already seen it

The examples are everyday: Uber and WhatsApp live location (the driver publishes, you subscribe and redraw the map), Microsoft Teams meeting status and attendee presence, typing indicators in chat apps (only a true/false flag travels, not your keystrokes), collaborative whiteboards like Miro, and Gather's virtual office where audio and video fade in as avatars get close.

## Who should watch

Front-end and full-stack developers who have used real-time features but never built one, and platform engineers who need a quick mental model before choosing a real-time backend. If you have already implemented pub/sub over WebSockets, this is a refresher. For further reading Norton recommends Addy Osmani's Learning JavaScript Design Patterns.

## Related Conf42 talks

- Vladi Stevanovic on why [every Node.js app should have real-time collaboration features](https://www.conf42.com/JavaScript_2023_Vladi_Stevanovic_nodejs_app_realtime_collaboration) at Conf42 JavaScript 2023.
- Mohammed Zubair Ahmed on [real-time chat performance with 100k active users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) at Conf42 JavaScript 2024.
- Venkata Sai Manoj Pasupuleti on [microfrontends for complex web applications](https://www.conf42.com/Platform_Engineering_2024_Venkata_Sai_Manoj_Pasupuleti_microfrontends_platforms_applications), the same event.

[Watch Vitor Norton's talk](https://www.conf42.com/Platform_Engineering_2024_Vitor_Norton_code_collaboration_realtime)

[Watch the talk on YouTube](https://youtu.be/RUreD6HcOYk).

## Watch the talk

[The Code Behind Every Real-Time Collaboration Tool](https://www.conf42.com/Platform_Engineering_2024_Vitor_Norton_code_collaboration_realtime) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
