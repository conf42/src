# A bootloader should do almost nothing, and Rust helps it do that safely

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/rustlang2023/rustboot-secure-bootloader-bosch-sbb

In short: Yashwanth Singh M (Bosch Global Software Technologies) at Conf42 Rustlang 2023 on rustBoot and Secure Building Blocks, signed firmware and safe updates

The safest bootloader is the one with the least code in it. At Conf42 Rustlang 2023, [Yashwanth Singh M](https://www.conf42.com/Rustlang_2023_Yashwanth_Singh_M_sbb_secure_building_blocks), Firmware Security Engineer at Bosch Global Software Technologies, presented Secure Building Blocks (SBB), an open source set of modular security components for embedded, IoT and automotive systems, and spent most of the talk on its centrepiece: rustBoot, a standalone secure bootloader written entirely in Rust.

## Why Rust, when the field already runs on C?

He starts by admitting the burden of proof. In automotive and embedded work, tried and tested C code is already running in the field, so a new language has to justify itself. The team shortlisted systems languages without a garbage collector, then looked at the data on memory safety. The figures he cites: around 70% of high-severity bugs in Chromium are memory safety bugs, Apple's OS releases show roughly 60% of vulnerabilities in that class (60.4% for version 14, 66.3% for 12), and Project Zero found memory corruption at the root of 68% of the issues it tracked.

His argument is that Rust removes that class by construction. Pointers are checked at compile time unless you opt into `unsafe`, `Send` and `Sync` stop data races at the type level, and the compiler can verify the absence of undefined behaviour. He estimates the language handles about 70% of the problem. The other 30% is design, which is where SBB comes in.

## Secure Building Blocks, plugged in where needed

SBB is meant to slot into existing stacks rather than replace them: secure boot, secure update, trusted firmware, secure authentication, secure communication, secure storage and secure processing, each as its own block. The crypto is designed to be swappable. If an elliptic curve breaks tomorrow, a different curve, or eventually a post-quantum algorithm, should drop in without rewriting the system. The benefits he lists include a smaller trusted computing base, less boot time complexity and no vendor lock-in.

## The bootloader that refuses features

rustBoot's design goals come from one idea: a bootloader handles only the bare essentials and offloads the rest to the firmware. No network stack, no USB, not even UART unless it's needed. His reasoning: "if you increase the size of your bootloader, you're going to increase the attack surface." Every protocol you add gives an attacker another way in.

The other goals follow from that: comply with the key requirements of the IETF SUIT standard, keep updates reliable, be predictable as well as fast, and use zero dynamic memory allocation, so no heap. Updates matter because the hardware outlives the crypto: "Hardware can stay for hundreds of years, but your software has to be updated every single time."

At the time of the talk rustBoot supported Arm Cortex-M and Cortex-A parts from families including STM, nRF, NXP, Raspberry Pi and ESP, aarch64 Linux booting, multi-slot flash partitioning, elliptic curve signatures via the RustCrypto crates, anti-rollback through version numbers, power-interruptible updates with fallback, and its own Rust-based signing tool. Arm TrustZone support was in a pull request.

## How a signed boot actually works

The middle of the talk is a clear walkthrough of the chain of trust. Immutable ROM code, flashed at manufacture, is the root of trust. It holds a public key, typically in one-time programmable fuses, where integrity matters and confidentiality doesn't. The developer signs a digest of the firmware with a private key, and at boot the digest is recomputed and checked against the signature before control moves on.

rustBoot splits execution into two stages. In the pre-handover stage, the boot ROM hands control to rustBoot, which checks every byte of a 256-byte header on the firmware: magic bytes, image size, timestamp, image type, the firmware digest, the digest of the embedded public key and the signature. In the post-handover stage, the firmware runs and uses a tiny rustBoot API to trigger and confirm updates. A new image downloads into an update partition, control returns to the bootloader, it verifies the image and swaps the partitions. A failed check or an interrupted update rolls back to the previous firmware.

## Who should watch

Embedded and firmware engineers weighing Rust for security-critical code, and anyone who wants a plain-language tour of secure boot. Secure communication, storage and processing are left for another talk.

## Related Conf42 talks

- David Oyinbo on [building safe and fast software](https://www.conf42.com/Rustlang_2023_David_Oyinbo_building_safe_fast_software_future) at Conf42 Rustlang 2023.
- John Darrington on [Rust at a nuclear laboratory](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust), from the same event.
- Venukumar Chirlawar on [edge computing security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) at Conf42 Rustlang 2024.

[Watch Yashwanth Singh M's talk](https://www.conf42.com/Rustlang_2023_Yashwanth_Singh_M_sbb_secure_building_blocks)

[Watch the talk on YouTube](https://youtu.be/2Wr3n7lnre8).

## Watch the talk

[SBB - Secure Building Blocks](https://www.conf42.com/Rustlang_2023_Yashwanth_Singh_M_sbb_secure_building_blocks) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
