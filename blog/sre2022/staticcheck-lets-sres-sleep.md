# Valid Go is not correct Go, and staticcheck guards the gap

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/staticcheck-lets-sres-sleep

In short: Xe Iaso (Tailscale) at Conf42 Site Reliability Engineering 2022 on go vet and staticcheck blocking the trivial Go bugs that page SREs at 3 a.m.

Code that never reaches production cannot page you at 3 a.m. At Conf42 Site Reliability Engineering 2022, Xe Iaso, Archmage of Infrastructure at Tailscale, showed three Go bugs that compile cleanly and fail at runtime, how go vet and staticcheck catch them in CI, and why this is ultimately a talk about SRE health rather than linters.

## Why doesn't the compiler catch these?

The Go spec describes valid programs, not correct ones. "The specification doesn't define what correct go code is, it only defines what valid go code is," Iaso said at Conf42 Site Reliability Engineering 2022. Proving correctness is an open research problem that, in Iaso's words, small scrappy startups like Google, Microsoft and Apple struggle with. Rust and Haskell make these mistakes harder, not impossible. Static analysis is the pragmatic middle path: closer to correct without porting everything to Rust.

Go also leaves these checks out of go build on purpose. The Go team would rather you compile buggy code than have the compiler reject valid code by accident, trusting tests, tools and human review to sit between the programmer and production. A subset of go vet checks with no known false positives runs automatically under go test; the rest belong in CI.

What static analysis can prove: resources you forgot to release, typos the compiler cannot see (often struct tags), invalid constants such as time formats, URLs and regular expressions, and a wide range of predictable crashes.

## Bug one: the deferred close in the wrong place

Reading an HTTP response body without closing it leaks the connection, and eventually the server runs out of sockets at 3 a.m. The obvious fix, deferring the body close right after the GET call, is also wrong: if the request failed, the response is nil and the deferred close panics on the way out. go vet flags it with `using resp before checking for errors`. Move the defer below the error check and it behaves.

## Bug two: the shadowed type assertion

Go lets you scope variables to an if statement, which makes it easy to shadow a variable with a type assertion of the same name. When the assertion fails, the inner variable is a zero-valued int, so the error branch reports an unexpected type of int, about a value that was never an int. It will confuse you thoroughly. staticcheck catches it; the fix is to give the asserted value its own name, such as xInt.

## Bug three: the nil that isn't nil

A custom error type with a pointer receiver, returned from a function whose return type is the error interface. If the function returns a nil pointer of that concrete type, the interface box still exists, so the not-nil check passes and calling Error() panics with a nil pointer dereference. staticcheck reports `doWork never returns a nil interface value`. Returning an untyped nil instead fixes it.

## Why is this an SRE talk?

Because the pager is a health problem. Iaso describes burnout from on-call that severely affected their health, a near panic attack the last time the pager went off, and permanent career changes made to never be in that position again. Pages should be for things that are measurably novel, not for errors that tooling could have blocked. Static analysis in CI will not make things perfect, but trivial errors stop shipping and people sleep better. "When the machines come to take our jobs, I hope that this is one of the first that they take," Iaso said.

Iaso closes by asking Go shops to sponsor Dominik Honnef, staticcheck's author, on GitHub: the better he sleeps, the better you sleep. For other languages, the honest advice is to research the equivalent tools with your team, because it is worth the teething pains.

## Who should watch

Go developers who have not added staticcheck to CI yet (there is a GitHub Action for it), and anyone who needs a persuasive case for why on-call sleep is an engineering concern.

## Related Conf42 talks

- Sylvain Kalache on [burnout and on-call in SRE](https://www.conf42.com/Observability_2026_Sylvain_Kalache_burnout_oncall_sre) at Conf42 Observability 2026.
- Joseph Hejderup on [static analysis for dependency tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools) at Conf42 DevSecOps 2022.
- Niladri Choudhuri on [SRE antipatterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns), also at SRE 2022.

[Watch Xe Iaso's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Xe_Iaso_static_code_analysis)

[Watch the talk on YouTube](https://youtu.be/dSug-XCD8S4).

## Watch the talk

[How Static Code Analysis Prevents You From Waking Up at 3AM With Production on Fire](https://www.conf42.com/Site_Reliability_Engineering_2022_Xe_Iaso_static_code_analysis) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
