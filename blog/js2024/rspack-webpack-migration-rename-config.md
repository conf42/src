# Moving from Webpack to Rspack starts with renaming one file

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/rspack-webpack-migration-rename-config

In short: Konstantinos Leimonis (Bit.dev) at Conf42 JavaScript 2024 on Rspack, the Rust bundler that speaks Webpack config, and how to migrate to it

If your Webpack build is slow enough to have its own coffee break, Rspack is the low-drama way out: a Rust-based bundler that keeps Webpack's configuration and most of its loaders and plugins. At Conf42 JavaScript 2024, Konstantinos Leimonis, Software Engineering Tech Lead at Bit.dev, walked through why Rspack exists, how to migrate, and the one CSS modules trap that will greet you on day one.

## How did we get from concatenation to Rspack?

Leimonis starts with a short history. The first bundlers did little more than concatenate scripts. Browserify (2013) let Node.js developers reuse code in the browser by crawling the CommonJS dependency tree into one file and polyfilling Node built-ins such as process, buffer and crypto. Webpack went further and built a dependency graph of every asset: CSS, images, SVGs, even HTML, all requirable from JavaScript. That gave us components as reusable bundles of assets, natural hot module replacement (HMR) and a huge loader and plugin ecosystem. Webpack reached 120 million downloads a month, and searching npm for webpack returns about 6,000 packages.

Success brought the bill: large bundles, slow HMR, long production builds, and a cottage industry of blog posts on making Webpack faster. Rspack came out of ByteDance, the company behind TikTok and CapCut, which runs many large monolithic applications with complex bundling needs. Production builds there had grown to as long as half an hour, and dev server cold starts could take several minutes.

## Why is it so much faster?

Rust, and parallelism. JavaScript has weak support for multithreading; Rspack's native code uses every core of a modern CPU. It ships as precompiled native code through NAPI-RS, a framework for building Node.js add-ons in Rust, with a JavaScript library on top that your build talks to like an SDK.

The headline features: fast startup, fast HMR, Webpack compatibility, framework agnosticism (React, Vue, Svelte), built-in CSS and asset handling, JSON and web workers, code splitting and tree shaking on by default, and Module Federation v2. In benchmarks it beats Webpack with Babel by a wide margin and holds up against Vite. Re.Pack, which bundles React Native with Webpack, reported five times faster builds and HMR after switching.

## What does a migration look like?

The happy path is three steps: add `@rspack/core` and `@rspack/cli` as dev dependencies and remove `webpack`, `webpack-cli` and `webpack-dev-server`; swap `webpack serve` and `webpack build` for `rspack serve` and `rspack build` in your npm scripts; rename `webpack.config.js` to `rspack.config.js`. He then pretends the talk is over. As Konstantinos Leimonis said at Conf42 JavaScript 2024: "That's actually a joke, a really bad joke, sorry for that."

The joke is only half a joke; for simple setups that is enough. To get the full speed you go further:

- **Loaders**: existing Webpack loaders work, but replace `babel-loader` with the Rust-based `builtin:swc-loader`, which handles TypeScript and JSX and avoids constant JavaScript-to-Rust round trips.
- **Asset loaders**: `file-loader` becomes `asset/resource`, `url-loader` becomes `asset/inline` (Base64 data URIs only for now), `raw-loader` becomes `asset/source`.
- **Plugins**: most Webpack built-ins exist under the same name and options, so `webpack.DefinePlugin` becomes `rspack.DefinePlugin`. `html-webpack-plugin` still works, but `rspack.HtmlRspackPlugin` is the Rust implementation and builds much faster.

## The CSS modules trap

The caveat he spends real time on: in a React project that imports `styles` from an SCSS module as a default export, Rspack compiles with only a warning and the app renders with no styles at all. You can change every import to `import * as styles`, but he'd rather not rewrite source code to switch tools. The alternative is config: enable the experimental `experiments.css`, set the CSS generator to `esModule: false` and the parser to `namedExports: false`, keep `sass-loader` with the rule type set to `css/auto` so Rspack decides between plain CSS and CSS modules, and drop `css-loader`. He has asked the Rspack team to make that the default.

## What has Bit seen in practice?

At Bit, Leimonis says customers who migrated saw builds at least three times faster, five times in some cases. Bit's Config Mutator wraps Rspack configuration in a descriptive API (set the mode, add TypeScript, React, CSS modules or SCSS) without knowing the generator and parser internals, and can adjust a config you already have.

He closes with the family built on Rspack: Rsbuild for an out-of-the-box dev setup, Rspress for static sites, Rsdoctor for analysing builds and Rslib for library authors.

## Who should watch

Anyone maintaining a large Webpack setup who wants faster builds without a rewrite. If you are already happy on Vite, this is a useful look at the other path.

## Related Conf42 talks

- Trishul Goel on [moving from a monolith to micro frontends](https://www.conf42.com/JavaScript_2021_Trishul_Goel_monolith_Microfrontends).
- Iniubong Obonguko on [server-side JavaScript with Nitro](https://www.conf42.com/JavaScript_2024_Iniubong_Obonguko_27_serversidejavascript_nitrojs_supercharging), at the same event.
- Luciano Mammino on [writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust).

[Watch Konstantinos Leimonis's talk](https://www.conf42.com/JavaScript_2024_Konstantinos_Leimonis_34_rspack_bundling_webdevelopment)

[Watch the talk on YouTube](https://youtu.be/csfhFDygawQ).

## Watch the talk

[The Next Generation of Web Bundling with Rspack](https://www.conf42.com/JavaScript_2024_Konstantinos_Leimonis_34_rspack_bundling_webdevelopment) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
