# Eight ways floating point lies to you, and the Rust crates that help

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/floating-point-traps-and-rust-fixes

In short: Prabhat at Conf42 Rustlang 2023 on floating-point pitfalls, from rounding and cancellation to equality tests, and the Rust tools that contain them

`0.1 + 0.2` is not `0.3`, and in 1991 a cousin of that bug sent a Patriot missile defence system off target. At Conf42 Rustlang 2023, Rust developer Prabhat maps the ways floating-point arithmetic goes wrong, one issue at a time, and pairs each with a fix from Rust's standard library or its crate ecosystem.

He is upfront about the format: this is a map, not a textbook. He wants you to know which problem you are looking at and where to search next. Most of it applies to any language; the solutions lean on Rust.

## Why care about the last bit?

The opening case is the Patriot failure in the Gulf War. The system tracked incoming Scud missiles using time measured in tenths of a second, and a tenth cannot be stored exactly in binary. The rounding error grew the longer the system ran, and because the radar predicted a missile's position from that time, the prediction drifted away from where the missile actually was.

## How is a float built?

A quick IEEE 754 refresher. Single precision is 32 bits: 1 sign bit, 8 exponent bits (biased by 127) and 23 significand bits. Double precision is 64 bits: 1, 11 and 52. The standard also defines extended precision (80 bits or more). Everything else in the talk follows from the significand having a fixed number of bits.

## The problems, and what to reach for

- **Limited precision.** Real numbers that don't fit get rounded. Fixes: fixed-point arithmetic with scaled integers (think cents, not euros), arbitrary-precision crates such as num-bigint, and picking `f32` or `f64` deliberately.
- **Rounding errors.** They accumulate across operations. Use decimal arithmetic via rust_decimal, round only when presenting results, avoid divisions where a multiplication will do, and consider interval arithmetic with the inari crate.
- **Loss of significance.** Subtracting two nearly equal numbers throws away the significant bits, also known as catastrophic cancellation. Reorder operations so the subtraction happens late, rewrite the formula algebraically, approximate functions with a Taylor series (his favourite, straight from first-year engineering), or go arbitrary precision with rug or rust-gmp.
- **Associativity.** His example adds the same three numbers grouped two ways and gets 1 in one case and 0 in the other. As he said at Conf42 Rustlang 2023: "So changing orders can lead to different results." Group explicitly with parentheses, order operations so the least lossy parts come first, and look at fused multiply-add, which multiplies and adds with a single rounding (Rust exposes it as `mul_add` on `f32` and `f64`).
- **Equality.** "Trust me, this one is the one which most of you will come across if you ever will work with the floating point numbers in your code," Prabhat said at Conf42 Rustlang 2023. Never `a == b`; compare `(a - b).abs()` against an epsilon (the standard library already ships `f64::EPSILON`), use relative error when magnitudes vary, use ULP comparison via the float_cmp crate's `ulps_eq`, or a fixed tolerance your domain can justify.
- **NaN and infinity.** Zero divided by zero or the square root of a negative number produce special values; `is_nan()` and `is_infinite()` let you check before they spread through a calculation.
- **Compiler optimisations.** Optimisers may reorder or combine float operations and change the result. He points at function attributes such as `#[inline(never)]` and `#[target_feature]`, plus RUSTFLAGS passed to the LLVM backend. This is the thinnest section, closer to a reading list than a recipe, so check the current Rust documentation before changing build flags.
- **Accumulated errors in loops.** Iterative sums drift. His fix is Kahan (compensated) summation, which carries the lost low-order bits forward in a second variable.

## The checklist to keep

He closes with the summary you'd pin above your desk: choose the float type for the precision you need; reach for rug, num-bigint-dig, inari, float_cmp or rust_decimal when accuracy matters; never compare floats directly; run error-propagation analysis to estimate how much error a calculation can accumulate; use Kahan summation in iterative code; control compiler float behaviour explicitly; and test numerical code with diverse inputs, edge cases included, so you don't ship your own Patriot.

## Who should watch

Developers about to write their first financial, scientific or sensor-handling code in Rust, and anyone who has stared at `0.30000000000000004` and wondered how deep the hole goes. Numerical analysts won't learn much new, but the crate list is handy.

## Related Conf42 talks

- Felipe Zapata on [using Rust for numerical applications](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications) at the same event.
- John Darrington on [Nuclear Rust](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust), where correctness is not optional, at Conf42 Rustlang 2023.
- Tim McNamara on [zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at Conf42 Rustlang 2022.

[Watch Prabhat's talk](https://www.conf42.com/Rustlang_2023_Prabhat_handling_floating_point_challenges)

[Watch the talk on YouTube](https://youtu.be/uXieRNrVqdg).

## Watch the talk

[Handling floating point challenges with rust](https://www.conf42.com/Rustlang_2023_Prabhat_handling_floating_point_challenges) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
