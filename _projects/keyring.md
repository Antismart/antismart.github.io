---
layout: page
title: Keyring
description: Policy-based authorization and verifiable signing — a NEAR smart-contract policy engine, MPC signing of domain-separated commitments, and independent verification.
img: assets/img/projects/keyring.svg
og_image: /assets/img/og/keyring.png # 1200x630 PNG: social scrapers do not render SVG
importance: 4
featured: true
category: "Security & decentralized systems"
kind: Technical project
domain: Security &amp; infrastructure
role: Author
stage: Technical project — NEAR testnet
stack: [NEAR, Rust, Smart contracts, MPC, TypeScript SDK, MCP]
repo: https://github.com/Antismart/keyring
toc:
  sidebar: left
---

<span class="eyebrow">Authorization · Verifiable signing · Developer tooling</span>

Keyring is a technical project exploring programmable authorization and verifiable signing workflows:
what it takes for an application to say _this request is allowed, here is the signature, and here is
how you can check that for yourself._

It is the blockchain work of mine written up in most depth here, which is why it carries this part
of the site. It is the example rather than the extent &mdash; the rest spans EVM chains, Solana and
Flow, and is mostly client or private work.

<table class="fact-table">
  <tr><th>Stage</th><td>Technical project. The signing lifecycle runs against <strong>NEAR testnet</strong> MPC — real signing, test network.</td></tr>
  <tr><th>My role</th><td>Author — architecture, contract design, signing lifecycle, SDK and interface surface.</td></tr>
  <tr><th>Repository</th><td><a href="https://github.com/Antismart/keyring">github.com/Antismart/keyring</a></td></tr>
  <tr><th>Pieces</th><td>NEAR smart-contract policy engine · access control · MPC signing · domain-separated commitments · independent verification · typed SDK and MCP interface.</td></tr>
</table>

## The problem: a signature that means too little

A key that can sign anything is an authorization system with exactly one rule: _hold the key_. That
is the default most applications inherit, and it fails in two directions at once.

It is too coarse at the moment of signing. "Can this actor sign?" is the only question asked, when
the question that matters is "can this actor sign _this_, _now_, under _these_ conditions?" Intent,
limits, context and the specific object being authorized all collapse into a single yes.

And it is too weak afterwards. A raw signature over an opaque blob tells a verifier that _someone_
with the key signed _something_. It does not say what the signer believed they were approving, or
which system and which operation the approval belongs to. Lift that signature into a different
context and, cryptographically, it is still valid.

Keyring is an exploration of what the alternative looks like when both halves are addressed:
authorization as policy a contract evaluates, and signatures bound to a commitment that states what
was approved.

## Architecture

<figure class="figure-plate">
  <img src="{{ '/assets/img/projects/keyring-architecture.svg' | relative_url }}" alt="Diagram: a caller using the typed SDK or MCP interface reaches a NEAR smart-contract policy engine holding authorization policy and access control. The decision is allow or deny. An allowed request becomes a domain-separated commitment, which NEAR MPC signs on testnet. The signature and commitment then go to an independent verifier.">
  <figcaption>The Gate C signing lifecycle: policy evaluation, commitment construction, MPC signing, independent verification.</figcaption>
</figure>

The design treats signing as a lifecycle with a gate in front of it — the **Gate C** architecture —
rather than as a function call. Four stages, each with a different trust property.

### 1. The policy engine, as a smart contract

Authorization rules live in a NEAR smart contract rather than in application code. That placement is
the point. Policy in application code is advisory: it is whatever the deployed binary happens to do
today, and it changes when someone pushes. Policy in a contract is public, versioned, and evaluated
somewhere the application does not control. A caller cannot talk its way past it, and an operator
cannot quietly relax it without leaving a record.

It also makes the rules auditable by people who are not trusted to read the source. Anyone can
inspect the policy that governs a key.

### 2. Access control

Underneath the policy sits the question of who is allowed to propose a request at all — which
identities exist, what each is entitled to reach, and how entitlements are granted and revoked.
Separating this from the policy rules keeps both tractable: identity and entitlement on one side, the
conditions a specific operation must satisfy on the other.

### 3. Domain-separated commitments

This is the part I find most interesting, and the part most often skipped.

Before anything is signed, the request is turned into a **commitment**: a canonical value that
encodes what is being authorized. The commitment is **domain-separated** — the encoding binds the
value to its context, so that a commitment produced for one purpose cannot be reinterpreted as a
valid commitment for another.

Domain separation is cheap and the absence of it is a classic source of real vulnerabilities. Without
it, two different operations can collide onto the same bytes, and a signature legitimately obtained
for the harmless one is also a valid signature for the dangerous one. Making the domain part of what
gets hashed closes that door structurally rather than by convention.

It also gives the verifier something concrete to work with. The signature is not over an opaque blob;
it is over a value that can be re-derived from the request, which is what makes the last stage
possible.

### 4. MPC signing

Signing goes through NEAR's multi-party computation signing rather than a key held by the
application. No single party holds the private key; the signature is produced collaboratively.

The security argument is straightforward — there is no key file to exfiltrate — but the architectural
argument is the one that shaped the design. When signing is a protocol rather than a local call, the
gate in front of it is not a software check that a compromised process can skip. Policy evaluation
becomes part of the path to a signature instead of a courtesy in front of it.

The lifecycle runs against **NEAR testnet**: real MPC signing against a test network, which is the
right place for a project at this stage.

### 5. Independent verification

The output is designed to be checkable by someone who does not trust the signer. A verifier takes the
request, re-derives the domain-separated commitment, and checks the signature against it. If the
re-derived commitment does not match what was signed, verification fails — no appeal to the signer's
good behaviour required.

This is the property that makes the rest of it worth building. Policy enforcement you have to take on
faith is documentation; policy enforcement that produces independently checkable evidence is a
security control.

## Developer surface

An authorization system people route around is not an authorization system, so the interface got real
attention.

**A typed SDK.** Request construction, policy interaction and verification are exposed through typed
interfaces, so that the shape of a request and what a verification result actually guarantees are
visible at the call site rather than buried in documentation. For a system whose value is precision
about what was authorized, a stringly-typed API would undercut the whole premise.

**An MCP interface.** Keyring also exposes a Model Context Protocol surface, which lets an agent
interact with the signing workflow through the same policy gate as any other caller. This is the
case that motivates the architecture most clearly: an autonomous caller is exactly the situation
where "the holder of the key may sign anything" is an unacceptable rule, and where policy that a
contract enforces — plus evidence a third party can verify — is worth the extra machinery.

## What I've taken from it

Three things.

The first is that **placement is a security property**. The same rule means something different in
application code, in a library, and in a contract — not because the logic changes, but because who
can change it does.

The second is that **the interesting work in cryptographic systems is at the boundaries**. The
primitives are not the hard part. What gets hashed, what the signature is understood to cover, and
what a verifier can conclude without trusting anyone — that is where the design lives, and where the
bugs live too.

The third is about tooling. Building the SDK alongside the protocol changed the protocol. Several
design decisions came from noticing that a correct call was awkward to write, which is usually a
signal that the model underneath is wrong rather than that the API needs sugar.

<ul class="project-links">
  <li><a href="https://github.com/Antismart/keyring">Repository &rarr;</a></li>
</ul>
