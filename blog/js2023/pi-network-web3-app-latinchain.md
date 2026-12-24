# Building a Pi Network web3 app with a JavaScript front and any backend

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/pi-network-web3-app-latinchain

In short: Cesar Cordero Rodriguez (LatinChain) at Conf42 JavaScript 2023 on building Pi Network apps with a JavaScript frontend and a Python or PHP backend

Most web3 tutorials start with MetaMask and Ethereum. At Conf42 JavaScript 2023, Cesar Cordero Rodriguez, co-founder representative at LatinChain and a senior Odoo technical consultant, starts somewhere else: Pi Network, its own Pi Browser, and the Pi API Platform. The takeaway is an architecture you already know. The frontend catches the payment request in JavaScript, the backend talks to the Pi platform in whatever language you like, and the answer travels back to the user.

It is a short, practical talk, essentially a guided tour of an open-source repository and the official docs, so set expectations accordingly.

## What is the Pi stack?

Three pieces, as he lays them out:

- **Pi Network**, a cryptocurrency based on Stellar that you mine from your phone daily. The talk's abstract puts the network at more than 45 million users.
- **Pi Browser**, which he describes as something like MetaMask, but specifically for Pi Network. It is where Pi apps run.
- **Pi API Platform**, the API you build Pi apps against.

His own project, LatinChain, is a Pi app where people play games daily using crypto, and it won the Pi Hackathon 2021. The code is public under the pi-apps organisation on GitHub, in Python, JavaScript and HTML.

## How does a payment flow work?

The heart of the talk is the request loop. The frontend, written in JavaScript or TypeScript, captures the user's request to pay. That request goes to your backend. The backend makes the call to the Pi API Platform, gets the response and returns it to the frontend, so the user gets an answer to what they asked for.

The point he keeps returning to is that the backend is your choice. LatinChain's production backend is Python on Odoo 14, with the models for the games and the Pi integration in the repository. The simpler first-app example in the repo's docs folder pairs client-side JavaScript with a PHP server script, precisely to show, as Cesar Cordero Rodriguez said at Conf42 JavaScript 2023, that "you can use any backend". The one thing you must keep in sync is the authentication setup: the same configuration on the client side and the server side, plus your app key from the Pi Browser developer portal.

He separates the two payment directions. User-to-app payments, where an end user pays your app, are covered by the LatinChain examples. App-to-user payments, where the app pays out, are in Pi's official documentation, with examples in Ruby, Node.js, Python, Go, Blazor and C#.

## The licence has a fence around it

One detail worth reading twice before you fork. LatinChain is open source, and you can build new apps on top of it, but only inside Pi Network: the licence does not let you take the system to a competing platform. If you are evaluating it as a starting point, check that the terms fit what you want to build.

## Who should watch

JavaScript developers curious about Pi Network specifically, who want a working reference repo and a map of where the official docs live. If you were hoping for smart-contract internals, chain mechanics or a security review, this isn't that talk; it is a pointer to code and documentation, delivered quickly. The recording ends with a look at Pi apps running inside Pi Browser, LatinChain among them.

## Related Conf42 talks

- Albert Groothedde on a [typesafe client for smart contracts](https://www.conf42.com/JavaScript_2023_Albert_Groothedde_javascript_client_smart_contracts), also at Conf42 JavaScript 2023.
- Jay McCarthy on [breaking into blockchain development with JavaScript](https://www.conf42.com/JavaScript_2021_Jay_McCarthy_Blockchain_Development) at Conf42 JavaScript 2021.
- Luis Cardoza Bird on [building blockchains in Go](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) at Conf42 Golang 2021.

[Watch Cesar Cordero Rodriguez's talk](https://www.conf42.com/JavaScript_2023_Cesar_Cordero_Rodriguez_develop_web3_webapp_python)

[Watch the talk on YouTube](https://youtu.be/v6kASIbpmos).

## Watch the talk

[How to develop a Web3 webapp in Blockchain, with JavaScript (Frontend) and Python (Backend)](https://www.conf42.com/JavaScript_2023_Cesar_Cordero_Rodriguez_develop_web3_webapp_python) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
