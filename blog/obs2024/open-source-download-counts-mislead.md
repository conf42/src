# Your open source download count is mostly bots, and other lessons from Scarf

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/obs2024/open-source-download-counts-mislead

In short: Avi Press (Scarf) at Conf42 Observability 2024 on what a billion open source downloads reveal - 100 downloads per user, bots, and nobody upgrading

A million downloads might be a million users, or one Watchtower instance with an itchy trigger finger. At Conf42 Observability 2024, Avi Press, founder and CEO of Scarf, shares what his company learned from analyzing more than a billion downloads of about 2,500 open source packages: on average there are roughly 100 downloads per unique user, much of the volume comes from automated systems, and most users never download a second version.

It is observability pointed at an unusual target, the adoption of the software rather than its runtime, and the numbers will change how you read every download badge.

## Where does the data come from?

Scarf runs a gateway in front of package and container registries. Maintainers publish through it, Scarf redirects the request to Docker Hub, PyPI, npm, GitHub releases or wherever the artifact lives, and passively records the metadata on the way. The IP address is enriched with metadata from providers such as Clearbit and 6sense (plus plain WHOIS) and then deleted along with other PII. The dataset mixes commercial and non-commercial projects, single-vendor and foundation-hosted ones (Apache, Linux Foundation, CNCF), and it skews American because Scarf's customers do.

The scale at analysis time: about 19 million anonymized origin IDs and 670 million downloads in the first quarter of the year alone.

## What counts as a user?

There is no login, so nobody knows exactly. Scarf uses two estimates that err in opposite directions. An endpoint ID is a hashed IP address, which undercounts: a corporate VPN puts thousands of people behind one egress IP. An origin ID hashes IP, user agent and other headers, which overcounts: one developer downloads from home, a café and the office. The real number sits between them.

About 2% of downloads come through detectable VPNs, he estimates at least 2.2%, so they don't wreck the analysis.

## Why are download graphs unreliable?

Because the ratio of total downloads to unique users averages about 100 to one, and swings from around 15 to one for some projects to far higher for others. CI pipelines, artifact mirrors, web crawlers, Renovate bot, Skopeo, Diun and Uptime Robot all show up as high-volume, low-signal clients. LinuxServer.io, which repackages popular apps as containers and was approaching 20 billion downloads, found in Scarf data that about half the pulls of its WireGuard image came from 20 users, probably misconfigured or overly eager update tools.

Avi doesn't soften the implication for investors who funded projects on their charts. He said at Conf42 Observability 2024 that "these download graphs are not reliable in any way, shape or form."

## What else shows up in a billion downloads?

- **Open source is everywhere.** Every country except a couple of near-empty territories, including points close to both poles. Government networks download it across most of the world, with the US, Brazil and Australia leading, even though governments rarely file GitHub issues.
- **Big business uses it.** About 1.2 million distinct businesses appear, covering 95% of the Fortune 500, measured from live traffic with no self-reporting.
- **Clouds and registries.** AWS dominates hosting traffic, with Hetzner third. Docker Hub leads container registries and was taking share back from GitHub Container Registry, with Quay a distant third.
- **User agents vary wildly.** Pip earns praise for sending a readable JSON blob with CPU architecture, a CI flag and system details. Homebrew and Docker do well too. Go's HTTP client, used under the hood by Helm, Kubernetes and plenty else, tells the server almost nothing.
- **Nobody upgrades.** `latest` is the top version for more than three quarters of packages, and most users who download a specific version never come back for another. Shipping a security patch is not the same as anyone running it.

## Why should maintainers care?

Avi's argument goes beyond vanity metrics. The registries already hold this data and mostly don't share it with the people who arguably own it. Companies that can't see how their open source is used struggle to commercialize it, hit a growth wall, and reach for license changes. Better, responsibly collected usage data is, in his view, part of keeping open source businesses on open source licenses.

His takeaways: pair raw downloads with a uniqueness measure, put rich information in your package manager's user agent if you maintain one, be pessimistic about upgrade adoption, and remember that your software is probably used far more widely than your issue tracker suggests.

## Who should watch

Open source maintainers, DevRel and product people at commercial open source companies, and anyone who has quoted a download number in a pitch deck. It is a vendor talk in that Scarf collects this data, but the findings stand on their own.

## Related Conf42 talks

- Anastasiia Zvenigorodskaia on [making open source profitable](https://www.conf42.com/Observability_2025_Anastasiia_Zvenigorodskaia_opensource_profitable_making) at Conf42 Observability 2025.
- Floor Drees on [sustainable open source](https://www.conf42.com/DevSecOps_2022_Floor_Drees_sustainable_open_source) at Conf42 DevSecOps 2022.
- Trista Pan on [growing a healthy open source community](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project).

[Watch Avi Press's talk](https://www.conf42.com/Observability_2024_Avi_Press_billion_downloads_learnings)

[Watch the talk on YouTube](https://youtu.be/pEt9llGhqLE).

## Watch the talk

[Open Source Success: Learnings from 1 Billion Downloads](https://www.conf42.com/Observability_2024_Avi_Press_billion_downloads_learnings) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
