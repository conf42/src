# Your Python profile is lying by omission, and eBPF fills in the C

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/ebpf-profiler-sees-native-python-frames

In short: Yonatan Goldschmidt (Granulate) at Conf42 Python 2022 on PyPerf, an eBPF profiler that samples every Python process plus native and kernel stacks

Most Python profilers show you Python frames and politely hide everything underneath. At Conf42 Python 2022, Yonatan Goldschmidt, Principal Engineer and research team lead at Granulate, showed why that is a mistake: PyPerf, an open-source eBPF-based profiler his team extended, samples every Python process on a box at once and stitches Python, native and kernel stacks into one flame graph. His own toy function turned out to spend its time in places he did not expect.

It is a short, focused talk and a good first look at what eBPF changes for profiling.

## Why not just use cProfile?

He starts with the two families of Python profilers. Deterministic profilers such as cProfile (plus Pyinstrument and Yappi) instrument every call. They are accurate and versatile in development, but intrusive: they may need code or deployment changes, and his slides put the overhead at up to 2x slower code. Not something you attach to production.

Statistical profilers like py-spy take samples at an interval from outside the process. No code changes, negligible overhead on the application itself, production safe. The catch is that py-spy still costs the system: it reads the interpreter's memory through system calls. Goldschmidt's team hit that wall profiling a large CPython application with hundreds of threads at high frequency, where py-spy simply was not fast enough. It is also per process: 50 Python applications means 50 py-spy instances.

## What eBPF brings

eBPF grew out of the Berkeley Packet Filter, the in-kernel virtual machine that tcpdump used for socket filters. Today its programs can attach to almost any point in the kernel, and a verifier ensures only safe programs run: no arbitrary syscalls, no arbitrary memory writes. For a profiler the key property is speed of access. An eBPF program can read the memory of the running Python process far faster than an external tool making system calls. His quick demo was opensnoop, a few lines of bpftrace that hook the open syscall and print every file opened on the machine.

## PyPerf: from proof of concept to system-wide profiler

PyPerf started as a proof of concept in the BCC repository (there is a Ruby sibling, rbperf). Granulate took it much further:

- support for all current CPython versions;
- system-wide: one PyPerf profiles every Python process on the host;
- native stacks, so C extensions such as json, pickle and NumPy, interpreter code and native libraries show up;
- kernel stacks, so you see the system calls your code triggers.

He notes these were relatively easy to add precisely because PyPerf runs on eBPF; a user-land profiler would have struggled to get there.

## Native code is not noise

The best part of the talk is a small exercise. He shows a short Python function and asks you to guess where the time goes, then reveals the native profile. String concatenation with += dominated, which he half expected. What surprised him was how much time went to calls to chr(), to loading globals, and to the % operator, while the comparison he had suspected barely registered.

"From our experience, we know that taking the native profile into account is very important when you want to truly understand what's going on," Yonatan Goldschmidt said at Conf42 Python 2022. The profile handed him a ranked to-do list: replace += with a join, cache the chr() results, then avoid the % operator. Many profilers drop native frames on the theory that you cannot change C code anyway. His point is that the C code tells you which Python line to change.

## Who should watch

Python engineers chasing CPU in production, and anyone who has stared at a py-spy flame graph and wondered what the interpreter was really doing. It is an introduction, not an eBPF internals session. PyPerf ships as part of gProfiler, Granulate's open-source, system-wide profiler that also covers Java, Go and Ruby.

## Related Conf42 talks

- Sooter Saalu on [writing your own eBPF programs](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf) at Conf42 Observability 2025.
- Everett Pompeii on [catching performance regressions](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions) at Conf42 Python 2023.
- Jaspreet Kumar on [Python performance optimization](https://www.conf42.com/Python_2025_Jaspreet_Kumar_python_performance_optimization) at Conf42 Python 2025.

[Watch Yonatan Goldschmidt's talk](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf)

[Watch the talk on YouTube](https://youtu.be/4R7qCQLjz2Y).

## Watch the talk

[Low Overhead Python Application Profiling using eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
