# FSI Numerical Analysis · Round 9

**Private research archive · version 1.0 · four phases, six research cycles**

AI-assisted mathematical research on stability, convergence and non-matching quadrature in fluid–structure interaction.

[中文说明](README.zh.md) · [Research status and dates](RESEARCH_STATUS.md) · [AI disclosure](AI_DISCLOSURE.md)

## Read the drafts

|Draft|Focus|Original manuscript|
|---|---|---|
|[Paper A](papers/Paper-A/README.md)|Explicit Robin–Neumann channel scheme, critical amplification and convergence for fixed initial data|[P3](phases/phase4/Paper-A.md)|
|[Paper B](papers/Paper-B/README.md)|Shifted periodic triangular grids, cancellation and sharp quadrature bounds|[P2](phases/phase4/Paper-B.md)|

Begin with the [Chinese reading guide](phases/phase4/Papers.zh.md) and [final report](phases/phase4/Summary.zh.md). The drafts need independent review. Priority and authorship are undecided.

## Explore the evidence

[Proofs](proofs/README.md) · [Reproduction guides and logs](experiments/README.md) · [Exact arithmetic](certificates/README.md) · [Audits and open questions](reviews/README.md) · [Literature](references/README.md)

The [archive](archive/) contains the four unmodified ZIPs and their original checksum records. [Phases](phases/) exposes the same 60 files for browsing. Topical indexes point to these files so that original relative links and experiment paths keep working.

## Check the snapshot

From a clean checkout of the annotated tag **round9-freeze-v1.0**, run the following from the repository root.

    git rev-parse 'round9-freeze-v1.0^{commit}'
    sha256sum --check SHA256SUMS.txt

The [manifest](MANIFEST.tsv) records source paths, byte counts and SHA-256 values for the content. The [checksums](SHA256SUMS.txt) cover the manifest and all other files except the checksum file itself. The Git commit identifies the entire tree. No scientific calculation is required to check file integrity.

This repository is private. No open license or permission to redistribute is granted. Publication, attribution and licensing decisions remain pending.
