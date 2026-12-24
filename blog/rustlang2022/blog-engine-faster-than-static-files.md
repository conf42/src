# A Rust blog that serves from RAM and beats nginx at static files

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/blog-engine-faster-than-static-files

In short: Xe Iaso (Tailscale) at Conf42 Rustlang 2022 on a Rust blog engine that renders compiled templates from RAM faster than static file servers

Xe Iaso's blog is dynamic, written in Rust, and so fast that readers assume it is a static site. At Conf42 Rustlang 2022, Xe, Archmage of Infrastructure at Tailscale, walks through how it works: Markdown loaded into RAM at startup, templates compiled to Rust functions, and a post lookup that is technically O(n) and in practice constant time. Then comes the hosting history that explains why it ended up that way, Kubernetes included.

## How can a dynamic site beat a static one?

Posts are Markdown with YAML front matter, written in Emacs. They are parsed with comrak, extended with custom HTML elements that lol_html rewrites through a bank of templates, which is how the conversation snippets and AI-generated hero images get onto the page. The page templates use ructe, which compiles a template syntax over HTML into Rust code. Loading the homepage calls a function that renders straight into a string buffer, from data already in memory.

Xe said at Conf42 Rustlang 2022: "Turns out serving things out of ram is very fast." To check, Xe benchmarked the site against nginx, OpenResty, Tengine, Apache, the Go standard library, warp and axum. None was faster except a Go binary with the whole site compiled into it, at about 200 MB, which was not viable.

ructe has costs: you declare types inside templates and must make sure the generated code imports the traits you need. Xe has been moving to maud, a procedural macro that turns its own DSL into HTML at compile time, with components as plain Rust functions. The short codes already use it.

## The linked list that should be a problem

Every post lives in memory in the moral equivalent of a linked list (a Vec of posts on the slides), so showing a post means walking the list. That sounds terrible for a high-traffic blog until you look at the analytics: the most read post is almost always the newest one, which sits at the front. At almost 300 posts, it is fine. Xe admits it may need rethinking one day.

Startup reads every post from disk with Tokio spreading the work across all cores, so loading is up to twelve times faster than doing it serially. Xe also credits Rust with lower cognitive load: a line of Rust that would be about 50 lines of Go.

## Stateless, mostly

Because everything is loaded into RAM, the site is stateless and can move to any server. The same in-memory data feeds RSS, Atom and JSON Feed, the last with a custom extension carrying extra front matter such as stream recordings, slides and series names.

The state lives in a separate personal API called mi, after the Toki Pona word for me. It handles POSSE (publish on your own site, syndicate elsewhere), announcing new posts on Twitter and Mastodon automatically, and receives and stores Webmentions, which the blog fetches at startup. The trade-off is some delay before a new mention shows up, which Xe accepts to keep the blog easy to move. Patreon remains manual, because its API does not let you create posts.

## How did it get here?

The history is the most fun part. Heroku's free tier hosted the first version, built on Lapis, a Lua web framework inside nginx, which parsed Markdown on every page load. It barely survived its first Hacker News front page; caching rendered HTML in OlegDB, a key-value store written in C by friends, is what got it through. Then Dokku, a self-hosted Heroku clone, because many apps could share one 5 dollar server. Then a rewrite in Go, nerd-sniped by people in the Go community Slack wanting a standard library web app example, first with PureScript and React and then plain server-rendered HTML for readers whose browsers skip JavaScript. That is where everything moved into RAM.

Traffic kept growing, past 100 GB a month for a mostly text site, with less than one post in ten going viral but each time all at once. When the Docker host started falling over, Kubernetes on DigitalOcean was next. Xe said at Conf42 Rustlang 2022: "So I decided to commission a freight train to mail a letter and I set up a Kubernetes cluster with digitalocean." It worked, with GitHub Actions continuous deployment, until stuck mounts and no root access made outages worse than on a single server. Now it runs on one big NixOS server, with nginx routing to a Unix socket.

## Who should watch

Anyone running a content site who reaches for a CDN or a static generator by reflex, and Rust web developers who want a real, opinionated example. Xe said at Conf42 Rustlang 2022 that "dynamic web apps can be very fast, especially if they are built to purpose." The talk is the proof, with jokes.

## Related Conf42 talks

- Andreas Moller on [a new way to build for the web](https://www.conf42.com/Rustlang_2024_Andreas_Moller_web_build_design_development) at Conf42 Rustlang 2024.
- Haseeb Majid on [reproducible development environments with Nix](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024.
- Leigh Capili on [cloud native Nix](https://www.conf42.com/Kube_Native_2024_Leigh_Capili_cloud_native_nix_development) at Conf42 Kube Native 2024.

[Watch Xe Iaso's talk](https://www.conf42.com/Rustlang_2022_Xe_Iaso_blog_hilariously_overengineered)

[Watch the talk on YouTube](https://youtu.be/6m6FUsi4kGc).

## Watch the talk

[My Blog is Hilariously Overengineered to the Point People Think it's a Static Site](https://www.conf42.com/Rustlang_2022_Xe_Iaso_blog_hilariously_overengineered) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
