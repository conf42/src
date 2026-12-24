# Your Go test suite already knows which syscalls your app needs

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/golang2024/seccomp-profiles-from-go-tests

In short: Alessio Greggi at Conf42 Golang 2024 on generating seccomp profiles from Go unit and integration tests with Harpoon, an eBPF syscall tracer

If your tests exercise most of your code, they also exercise most of the system calls your binary will ever make. Alessio Greggi, a software engineer, used his Conf42 Golang 2024 talk to turn that observation into a pipeline: trace the syscalls your Go tests trigger, and ship a seccomp profile as a build artifact next to the binary. The word almost in the title is there for a reason, and the honest part about where the approach breaks is the most useful bit of the talk.

## What is a seccomp profile, and why build it in CI?

Seccomp is a Linux kernel feature that restricts which system calls a process may make. A profile is the list of allowed (or denied) syscalls attached to a program. Alessio Greggi said at Conf42 Golang 2024: "So it works as a firewall for system calls." Kubernetes uses it heavily, including a default profile that blocks the most dangerous calls.

Hand-writing a tight profile for your own service is tedious and easy to get wrong. His idea is to generate it at the end of the test pipeline, and to treat its quality as a function of coverage: if your tests cover 70% of the code, the extracted syscall list is reliable for that 70%. Go helps here. Coverage for unit tests arrived in Go 1.2, and Go 1.20 added coverage for integration tests, which pushes the measured percentage up considerably.

Deployment is the easy half. An init container downloads the profile from the artifact registry, drops it on the node under the kubelet's seccomp directory, and the application container references it with a `Localhost` seccomp profile in its security context.

## Integration tests are easy, unit tests are noisy

For integration tests you build the binary, run it under `strace` or `perf` with scripts that check the expected results, and collect what it calls. Done.

Unit tests are where it gets awkward. You cannot `strace go test`, because `go test` compiles and runs the test binary in one go, and you would trace the toolchain along with your code. Building the test binary separately with `go test -c` and tracing that is better, but still noisy: test setup that reads fixtures from disk shows up as file opens and reads your function never makes.

## Harpoon: trace only while the function runs

His answer is Harpoon, a small eBPF tool. You build the test binary, find the mangled symbol of the function you care about with `objdump --syms`, and run `harpoon -fn <symbol> ./binary.test`. Harpoon attaches a uprobe at the function's entry and a uretprobe at its return, and only records syscalls between the two. In his demo, tracing an `InterfaceExists` function from one of his own iptables-related projects yields just the syscalls that function makes.

## Where does it break?

Uretprobes and Go do not get along. A uretprobe works by overwriting the probed function's return address with the address of a trampoline into the eBPF program. Go stacks move around at runtime, which he attributes to the garbage collector, so the restored instruction pointer can be wrong and the program can be corrupted, or the return is simply never reported.

The workaround, from a long-standing bcc issue, is to skip uretprobes entirely: uprobes can be attached at arbitrary offsets, so Harpoon places one uprobe on every `RET` instruction in the function to simulate the return probe.

That workaround forced a library change. Harpoon started on iovisor's gobpf, which sits on bcc and could not attach uprobes at offsets. Moving to Aqua Security's libbpfgo, a wrapper over libbpf, made offsets possible and brought CO-RE (compile once, run everywhere), so the eBPF program no longer needs GCC at runtime and can be built once in a pipeline and distributed.

## Who should watch

Go developers running workloads on Kubernetes who keep meaning to tighten seccomp but never get past the default profile, and anyone curious about the practical friction of uprobes on Go binaries. It is a short talk about an experiment, not a finished product: the profile is only as good as your coverage, and branches your tests skip are syscalls your profile will block in production.

## Related Conf42 talks

- Thomas Labarussias on [protecting applications with Falco and eBPF](https://www.conf42.com/Observability_2023_Thomas_Labarussias_falco_ebpf_protect_applications).
- Sooter Saalu on [writing eBPF programs](https://www.conf42.com/Observability_2025_Sooter_Saalu_writing_programs_ebpf).
- Julien Breux on [Testcontainers for Go](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) at the same event, for integration tests worth tracing.

[Watch Alessio Greggi's talk](https://www.conf42.com/Golang_2024_Alessio_Greggi_secured_project_tests)

[Watch the talk on YouTube](https://youtu.be/Z8IHOTlG3pM).

## Watch the talk

[How we almost secured our project by writing more tests](https://www.conf42.com/Golang_2024_Alessio_Greggi_secured_project_tests) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
