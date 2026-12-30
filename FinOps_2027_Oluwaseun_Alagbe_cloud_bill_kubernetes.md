# Cutting a $25,000 monthly cloud bill to under $1,000 on self-managed Kubernetes

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Oluwaseun Alagbe](https://www.conf42.com/speaker_Oluwaseun_Alagbe) (Head of Engineering @ Joble and MyHives), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Oluwaseun_Alagbe_cloud_bill_kubernetes

## Abstract

When I took over the infrastructure at Joble and MyHives, the cloud bill was over $25,000 a month. The platform worked, but it hadn't been planned with cost in mind. We now run the same product for under $1,000 a month.

In this talk I'll go through how we did it. We run 100 microservices on Kubernetes that we manage ourselves, and we picked the machine sizes from what each service was actually using. I also wrote a custom autoscaler, and I'll explain how it decides when to scale.

GPU servers needed a different approach. At an earlier job I automated tearing them down and rebuilding them, which takes under 30 seconds, and the cloud spend there went down by 90%. I'll show how that works.

I'll also talk about what I left alone, like security and being able to scale when more customers come in. If you've been asked to bring a cloud bill down and you don't know where to begin, this talk is for you.

## How to cite this talk

Oluwaseun Alagbe, "Cutting a $25,000 monthly cloud bill to under $1,000 on self-managed Kubernetes", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Oluwaseun_Alagbe_cloud_bill_kubernetes
