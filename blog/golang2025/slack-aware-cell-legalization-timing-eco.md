# Timing ECOs that stop creating new violations

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/slack-aware-cell-legalization-timing-eco

In short: Puneet Gupta of Block at Conf42 Golang 2025 on slack-aware post-routing cell legalisation, so chip timing fixes stop spawning fresh violations.

Every chip designer knows the loop: apply a timing fix, the tool legalises the new cell somewhere far away, the new wire creates a fresh violation, repeat. At Conf42 Golang 2025, Puneet Gupta, Principal ASIC Physical Design Engineer at Block, presented a slack-aware approach to post-routing cell legalisation that orders which cells may move by how critical their timing is, so an engineering change order (ECO) fixes what it was meant to fix and nothing else breaks.

To be clear about scope: this is a physical design talk about place and route, not about the Go language. If you write Go for a living, it is an unusually clear look at a very different kind of optimisation problem.

## Why the default legaliser hurts

ECOs arrive from many places: timing closure in scenarios the place-and-route run did not cover, logic fixes from design verification, and DRC or LVS clean-up. To insert a buffer or upsize a cell in a dense area, neighbouring cells must move. Puneet's point is that conventional legalisation works on net length and free space, not slack. It shoves cells wherever there is room, and in congested regions that can be far from the driver, so the new route causes setup or hold violations, sometimes through crosstalk.

## Sort cells by slack, then move the safe ones first

The method has a clear sequence:

1. Run full timing analysis around the ECO area.
2. Tag every nearby cell with its slack and filter.
3. Fix the critical cells in place.
4. Legalise the unfixed cells with relative placement: shift the neighbour by a track first, then the cell, so everything moves together.
5. Refine iteratively, updating timing only for the affected cells, until timing is clean.

He groups cells into four tiers. Most critical (flops, typically) are hard-fixed and only nudged for DRC. Moderately critical cells, like a three-input AND driving several critical loads, are also hard-fixed at first. Minor negative-slack cells are soft-fixed, and non-critical cells move freely. Legalisation then works from the least critical tier upwards. Because the most critical paths are never disturbed first, the process does not generate new violations.

## The results he reports

On a 7-nanometre mobile SoC and on dense CPU, GPU and neural network accelerator designs, Puneet reports worst negative slack improving by 15%, ECO cycle time down by 40 to 50% because fixes stop spawning new ones, fewer ECOs overall (about half), and less congestion in the ECO regions. The runtime cost stays low because only selected cells are legalised and timing updates are incremental.

## It slots into existing flows

The implementation is practical: Tcl scripts that report slack per cell, write the list to CSV, sort it, and feed it back into the tool, which already has the needed commands. That means no new EDA product, just a smarter order of operations. He also sees room to extend the same idea to power and area targets.

## Who should watch

Physical design and timing closure engineers on advanced nodes, especially anyone fighting high-utilisation blocks. Software engineers curious about how much of chip design is really a scheduling problem will enjoy it too. People expecting Go content should pick another session.

## Related Conf42 talks

- [Ramalinga Reddy Kotapati on physical design from FinFET to gate-all-around](https://www.conf42.com/Internet_of_Things_IoT_2024_Ramalinga_Reddy_Kotapati_chip_technology) for next-generation chips.
- [Naveen Desai on AI-powered observability in semiconductor design](https://www.conf42.com/Observability_2025_Naveen_Desai_design_semiconductor_40), monitoring and analytics for faster design cycles.

[Watch Puneet Gupta's talk](https://www.conf42.com/Golang_2025_Puneet_Gupta_timing_optimization_design)

[Watch the talk on YouTube](https://youtu.be/Z-PseqqAi64).

## Watch the talk

[Enhancing Timing Closure with Slack-Aware Post-Routing Cell Legalization in ECO](https://www.conf42.com/Golang_2025_Puneet_Gupta_timing_optimization_design) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
