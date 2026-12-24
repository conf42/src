# Building Battleship with React, Socket.IO and an anti-cheat idea

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/battleship-with-react-and-socket-io

In short: Andrey Makarov (Islamic Coin) at Conf42 JavaScript 2023 on building a Battleship game with React, Node.js and Socket.IO, AI opponent included

Battleship is a distributed systems problem in disguise: two players, hidden state, and a referee who must not leak it. At Conf42 JavaScript 2023, Andrey Makarov, Lead Software Engineer at Islamic Coin, builds the game in React with a Node.js and Socket.IO backend, shared game logic in between and an AI opponent on the server. It is a weekend-project talk with a clear goal. Andrey Makarov said at Conf42 JavaScript 2023: "purpose of this video is to inspire you to create your own games."

## The rules, as code

Each player has a 10 by 10 board. Ships go horizontally or vertically and must not touch, and the fleet is the variant he settled on: one carrier of five cells, two battleships of four, three cruisers of three and four destroyers of two. Hit a ship and you shoot again; miss and the turn passes.

The interesting design choice is the flow. A player's shot goes to the server, the server asks the opponent what is at that position, the opponent answers with the result and its new board state, and the server caches it and returns the result to the shooter. Neither client ever holds the other's board. Cells are unknown, missed, killed or filled, and an opponent's filled cells are reported back as unknown.

## Shared logic, three folders

The repo has client, server and a shared folder used by both sides (he admits a proper package would be cleaner, but this is a demo). The shared code does the heavy lifting:

- **Board generation.** For each ship, find every legal position, pick one at random, place it and mark its surroundings as missed so the next ship can't touch it. Once every ship is placed, clear those markers.
- **Firing.** A miss on an unknown cell marks it missed. A hit checks the neighbours in every direction; if the whole ship is down, the cells around it become missed automatically.
- **Sunken ships.** Scan the board for killed cells, follow each ship to its ends and confirm it is surrounded by misses, then sort from biggest to smallest.
- **Game over.** Check whether any filled cells remain.

## An AI that finishes what it starts

The server-side AI generates its own random board on a new game. On its turn it looks for wrecked ships, ones hit but not sunk, and fires next to them; otherwise it picks a random unknown cell. A game class caches both boards and switches the active player, and Socket.IO handlers cover new game against the AI, fire, and the catch event for answering an opponent's shot. He notes the class could later get observers so third parties can watch a match.

On the React side there are four scenes: setup (generate a board until you like it, then press ready), the game itself (your board and the opponent's side by side), and win and lose screens. In the live run the colours are off, the AI sinks one of his ships, and he wins anyway.

## What is missing, by his own account

Makarov is clear that many aspects aren't covered, real player-against-player multiplayer first among them. His two improvement ideas are the best part of the talk:

- **Stop cheating with a hash.** Each client hashes its board at generation (he suggests MD5 is enough here) and sends it to the backend, which stores both hashes; at the end of the game, a hash that doesn't match the final board exposes a player who moved ships mid-game.
- **A statistical AI.** After enough games, compute where players most often place ships and start shooting there.

## Who should watch

JavaScript developers who want a small, complete Socket.IO project to learn from, and anyone who agrees with his point that react can be used not only for forms. Experienced game developers will find nothing new; it's a friendly build-along.

## Related Conf42 talks

- Courtney Yatteau on [React and the art of gamification](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend) at Conf42 JavaScript 2024.
- Mohammed Zubair Ahmed on [real-time chat performance with 100k active users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers).
- Victor Lebrun on [canvas pixel transformation](https://www.conf42.com/JavaScript_2020_Victor_Lebrun_canvas_pixel_transformation) at Conf42 JavaScript 2020.

[Watch Andrey Makarov's talk](https://www.conf42.com/JavaScript_2023_Andrey_Makarov_battleship_game)

[Watch the talk on YouTube](https://youtu.be/g6rL7r69ok8).

## Watch the talk

[Battleship game](https://www.conf42.com/JavaScript_2023_Andrey_Makarov_battleship_game) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
