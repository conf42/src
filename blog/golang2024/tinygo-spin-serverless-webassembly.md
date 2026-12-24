# TinyGo plus Spin, a serverless Go app with no container inside

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/tinygo-spin-serverless-webassembly

In short: Thorsten Hans (Fermyon) at Conf42 Golang 2024 on building serverless Go apps with TinyGo and Spin, and running them on Fermyon Cloud or SpinKube

A container image for a Go web app ships the app plus a slice of an operating system. A WebAssembly module ships the app. At Conf42 Golang 2024, Thorsten Hans, Senior Cloud Advocate at Fermyon, builds serverless Go apps with TinyGo and the open source Spin framework, from hello world to a CRUD API on SQLite, and then deploys the same module to Fermyon Cloud and to Kubernetes with SpinKube.

Fair warning on scope: Thorsten works for the company behind Spin, and the deployment targets are Fermyon's. Spin and SpinKube are open source, and the Go code is plain net/http style.

## Why WebAssembly on the server at all?

Wasm is a binary instruction format executed by a stack-based virtual machine. It was invented for the browser (Adobe Photoshop in a tab is his example), but the strict sandbox and near-native speed are what pulled it onto servers. Thorsten lists four properties. Small, because the distributable is just the app, no web server baked in. Secure, because every module runs sandboxed and gets nothing by default, not even read access to a temp folder, until you grant it. Fast, with near-native performance (freaking fast, in his words). Portable, which is his favourite: x64 or ARM64 stops mattering. "We compile it once and we run it everywhere," Thorsten Hans said at Conf42 Golang 2024, a promise Java fans will recognise, this time with a sandbox.

## What does Spin give a Go developer?

Three pillars: a CLI for the inner loop, lightweight language SDKs so you are not coding against raw Wasm APIs, and a runtime for local runs built on Wasmtime. The demo starts with spin new from the http-go template. You get the usual go.mod and main.go plus a spin.toml manifest, where triggers decide which event invokes which component (here, an HTTP trigger on every route).

spin build runs tinygo build targeting WASI, the WebAssembly System Interface, and spits out a .wasm file. spin up serves it on port 3000, spin watch gives hot reload. The handler is registered inside init by convention and uses the same http.ResponseWriter and http.Request you have used for a decade.

From there he adds the Spin SDK's router with a route parameter, returns a 400 when the parameter is missing, and encodes a JSON response with the standard library's encoder. The point: the Go standard library and third-party packages work as usual.

## A real CRUD API on SQLite

The bigger sample is a full CRUD API backed by SQLite, using Google's uuid package and sqlx for struct scanning. The app has to be explicitly granted access to a database named default in the manifest, which is the sandbox showing its teeth. Handlers validate input and shape responses; a persistence package owns the SQL, with separate create and read models so clients cannot pick their own IDs. A migrations file seeds the table at startup, with items such as dog mode, full self driving and sentry mode, which is either a feature list or a confession about his car.

## Where can you run it?

Three places. Fermyon Cloud: spin cloud deploy uploads the app, notices it wants a database, offers to create one (it was called affectionate-melon) and has everything live in seconds; a spin cloud sqlite command runs the migrations. SpinKube, the open source stack for running Spin apps next to containers on any cluster: push the app as an OCI artifact (to ttl.sh, which keeps it for 24 hours), point a runtime config at a libSQL server already in the cluster, scaffold the manifest and pipe it into kubectl apply. Two replicas come up behind a service via a containerd shim. And Fermyon Platform for Kubernetes, the commercial option for denser packing.

His design choice is nice: SpinKube's scaffold prints YAML and stops, so you can use kubectl, Helm or GitOps as you like.

## Who should watch?

Go developers curious about Wasm beyond the browser, and platform teams wondering whether functions-on-Kubernetes can be lighter than a pod per service. The samples are at [ThorstenHans/conf42-golang-samples](https://github.com/ThorstenHans/conf42-golang-samples).

## Related Conf42 talks

- Alex Casalboni on [WebAssembly from cloud to edge](https://www.conf42.com/Golang_2025_Alex_Casalboni_cloud_edge_webassembly) at Conf42 Golang 2025.
- Sohan Maheshwar on [WebAssembly and the future of cloud](https://www.conf42.com/Cloud_Native_2024_Sohan_Maheshwar_future_cloud_webassembly).
- Deepu K Sasidharan on [containerless Kubernetes with WebAssembly](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly).

[Watch Thorsten Hans's talk](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly)

[Watch the talk on YouTube](https://youtu.be/cU0oUbg5xsA).

## Watch the talk

[Go-ing Serverless with WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
