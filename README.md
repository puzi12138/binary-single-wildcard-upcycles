# Single-wildcard upcycles

[简体中文](README.zh-CN.md) · **English**

This repository contains a self-contained proof about cyclic partial words with one wildcard in every window.

## Main result

Let an order-$`n`$ single-wildcard upcycle over an alphabet $`\Sigma`$ be a cyclic word in which every length-$`n`$ window contains exactly one wildcard, and every word of $`\Sigma^n`$ matches exactly one window.

For the binary alphabet and $`n\ge2`$, such an upcycle exists exactly when

```math
n=2^k,\qquad k\ge2.
```

The proof gives an explicit order-doubling construction. More generally, for every even alphabet size $`q`$, any order-$`n`$ single-wildcard upcycle produces one of order $`2n`$ over the same alphabet.

The binary order-4 seed `001*110*` therefore yields all binary orders $`4,8,16,\ldots`$. The divisibility argument proves the necessary power-of-two condition, while the construction proves existence for every such order.

## Contents

- [Full proof in English](proofs/binary-upcycle-doubling.md)
- [完整中文证明](proofs/binary-upcycle-doubling.zh-CN.md)
- [Standard-library verification script](code/verify_binary_upcycles.py)

The script checks the seed, several doublings, and the cited order-8 examples. It verifies finite examples and is separate from the analytic proof.

## Scope and sources

The binary classification addresses the single-wildcard, diamondicity-one case. It does not classify all upcycles or all alphabet sizes. The definition and the surrounding open-problem context follow Fillmore, Goeckner, Kirsch, Martin, and McGinnis. The order-doubling proof is written in the accompanying manuscript and uses the standard de Bruijn interleaving idea.

- [Fillmore et al., *The Existence and Structure of Universal Partial Cycles*](https://link.springer.com/article/10.1007/s10623-026-01841-x)
- [Chen, Kitaev, Mütze, and Sun, *On universal partial words*](https://dmtcs.episciences.org/articles/3690)
- [Mitchell, Etzion, and Paterson, *A method for constructing decodable de Bruijn sequences*](https://etzion.net.technion.ac.il/files/2016/02/P42.pdf)

More topics and results are listed in the [mathematics research catalog](https://github.com/puzi12138/math-research).
