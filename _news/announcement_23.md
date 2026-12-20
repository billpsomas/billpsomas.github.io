---
layout: post
title: "Accepted to ICLR 2027 — Global Average Precision for Representation Learning 🎉"
date: 2026-12-20
categories: news
related_posts: false
description: "Our paper on global average precision as a training loss has been accepted to ICLR 2027."
---

Our paper "Global Average Precision for Representation Learning" has been accepted to [ICLR 2027](https://iclr.cc/).

Authors: Bill Psomas, Mohammad Mahdi, Michalis Thomas, Danda Pani Paudel, Giorgos Tolias, Giorgos Kordopatis-Zilos.

Retrieval metrics like mAP, and losses like InfoNCE and per-query AP surrogates, all judge one query at a time. None of them asks whether similarities are comparable across queries, which is exactly what any system with a single decision threshold depends on. Global average precision does, by ranking all query-candidate pairs in one list and computing a single AP. `gSAP` is a differentiable surrogate of it, and it takes the same input as the losses it replaces — a similarity matrix and a binary matrix marking the positive pairs — so it drops straight into their place.

Code, paper and results are on the [project page](https://vrg.fel.cvut.cz/gsap/).
