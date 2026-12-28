# Your Pods Are Not Draining: What Actually Happens to TCP and UDP When Kubernetes Terminates

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Jay Suresh Nirmal](https://www.conf42.com/speaker_Jay_Suresh_Nirmal) (Senior Software Engineer @ Meazure Learning), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Jay_Suresh_Nirmal_pods_draining_kubernetes

## Abstract

Every guide to graceful shutdown on Kubernetes was written for HTTP. Send
SIGTERM, stop accepting new requests, finish the ones in flight, exit before the
grace period expires. It works — for TCP, for request-response traffic, for
services whose connections are short.

Then you run something that holds long-lived UDP flows, and none of it applies.
There is no connection to close. There is no in-flight request to finish. The
load balancer has no idea anything changed, and keeps steering packets at a
pod that is already gone.

I built a tool to measure what actually happens, and ran it across two
environments: a local kind cluster and EKS behind a Network Load Balancer. The
short version is that graceful shutdown is not transport agnostic. TCP and UDP
flows meet entirely different fates during the same termination, under the same
configuration, and the difference is not small.

The talk covers what the kubelet actually does and in what order, why your
container may never receive SIGTERM at all if it is PID 1 without a signal
handler, why a grace period shorter than your drain time guarantees dropped
connections, and what the load balancer is doing while all of this happens.

The tool is open source and the trial records are public, so every number is
reproducible rather than asserted.

## How to cite this talk

Jay Suresh Nirmal, "Your Pods Are Not Draining: What Actually Happens to TCP and UDP When Kubernetes Terminates", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Jay_Suresh_Nirmal_pods_draining_kubernetes
