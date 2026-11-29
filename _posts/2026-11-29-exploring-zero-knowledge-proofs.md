---
layout: post
title: Exploring Zero-Knowledge Proofs
date: 2026-11-29
description: Working notes on proving a statement without revealing what makes it true — and where that is actually useful.
tags: [cryptography, engineering]
categories: [notes]
status: draft
---

> **Draft.** These are study notes becoming an article, not a tutorial from someone who has shipped a
> production ZK system. Treated as such.

## What this piece is about

Getting from the one-line definition to an actual mental model, written for the version of me that
had read five introductions and still couldn't say what a proof system buys you.

## What it will cover

- **The three properties, stated plainly.** Completeness, soundness, zero-knowledge — and which one
  is doing the work in any given application.
- **Interactive to non-interactive.** The intuition for why you can take the verifier out of the loop.
- **What a circuit actually is.** The part that clicked slowest for me: the program isn't executed,
  it's expressed as constraints that a witness has to satisfy.

```text
statement:  "I know x such that H(x) = y"
public:     y
private:    x          (the witness)
circuit:    H(x) == y  (the constraint the witness must satisfy)
```

- **Where the cost lives.** Proving time, verification time, setup. Why the asymmetry is the point.
- **Honest use cases versus decorative ones.** Private state, succinct verification of expensive
  computation, selective disclosure of credentials. And the cases where a signature and a boring
  database would do.
- **How this connects to work I've done.** [Keyring]({{ '/projects/keyring/' | relative_url }}) deals
  with commitments and independent verification without needing ZK, which is a useful baseline for
  understanding what ZK would add.

## Questions I still need to answer

- For an application-level engineer, where is the realistic entry point: writing circuits, or
  consuming someone else's proof system well?
