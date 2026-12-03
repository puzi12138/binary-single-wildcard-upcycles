# Doubling the order of single-wildcard upcycles

**English** · [简体中文](binary-upcycle-doubling.zh-CN.md)

Let $`\Sigma=\{0,1,\ldots,q-1\}`$ be an alphabet. A **single-wildcard upcycle of order $`n`$** is a cyclic word over $`\Sigma\cup\{\ast\}`$ with one $`\ast`$ in each length-$`n`$ window. Every word in $`\Sigma^n`$ must match exactly one window, with that window's $`\ast`$ standing for any letter of $`\Sigma`$. For $`q=2`$ and $`n\ge2`$, such a cycle exists exactly when $`n=2^k`$ with $`k\ge2`$. This gives the existence assertion of Conjecture 9.1 of Fillmore, Goeckner, Kirsch, Martin and McGinnis. [*The existence and structure of universal partial cycles*, §9](https://link.springer.com/article/10.1007/s10623-026-01841-x)

**Doubling theorem.** For even $q\ge2$ and $n\ge2$, any single-wildcard upcycle of order $n$ over $\Sigma$ gives an explicit single-wildcard upcycle of order $2n$ over the same alphabet.

## Lift the input to a de Bruijn cycle

Let $U$ be the input cycle of length $L$. Its $L$ windows each match $q$ distinct words, so $L=q^{n-1}$. Index all cycles from zero and read their windows cyclically. A superscript on a word denotes concatenation of that many copies.

Write $U[b]$ for the word formed by replacing every $\ast$ in $U$ by the letter $b$. Form the cycle

```math
W=U[0]\,U[1]\,\cdots\,U[q-1].
```

The windows of $W$ starting at $i,i+L,\ldots,i+(q-1)L$ correspond to the same window of $U$ at $i$. Its wildcard falls in a different copy for each of these starts, even if the window crosses a join. The $q$ windows of $W$ therefore give all $q$ substitutions for the wildcard. Thus $W$ is an ordinary de Bruijn cycle of order $n$, with each word in $\Sigma^n$ appearing once. This particular filling is an instance of the lift in Remark 6.6 of Fillmore et al. [Fillmore et al., §6](https://link.springer.com/article/10.1007/s10623-026-01841-x)

Rotate $W$ so that its unique $0^n$ starts at position zero. Rotate $U$ by the same displacement modulo $L$. For $w\in\Sigma^n$, let $d(w)$ be its start in $W$ and let $p(w)$ be the unique matching start in $U$. The projection from $W$ to $U$ gives

$$
d(w)\equiv p(w)\pmod L,\qquad d(0^n)=p(0^n)=0.
$$

## Distribute the windows of the auxiliary cycle among residues

Let $h=L/2$, an integer since $q$ is even. Take $V$ to be $W$ with its first zero deleted. Form two cycles of the same length $M=qhL$,

$$
A=U^{qh},\qquad B=0^h V^h.
$$

Here $|V|=qL-1$, so $|B|=h+h(qL-1)=M$. We claim that for each $w\in\Sigma^n$, its occurrences in $B$ have starting positions $i$ for which $i-p(w)\pmod L$ takes every value in

```math
R=\{0,\ldots,h-1\}
```

exactly once.

The $h$ starts in the initial block $0^h$ give $0^n$, because the first copy of $V$ begins with $n-1$ zeros. Their residues are precisely $R$. Each copy of $V$ is followed by at least $n-1$ zeros, including the last copy, which is followed cyclically by $0^h V$. Thus every window starting inside a copy of $V$ sees the same continuation across its end as in the cyclic $W$. These starts give the windows of $W$ at $1,\ldots,qL-1$ in order. In particular all these windows differ from $0^n$.

For $`w\ne 0^n`$, the copy of $`V`$ indexed by $`j\in\{0,\ldots,h-1\}`$ contributes the start

$$
i=h+j(qL-1)+d(w)-1.
$$

As $d(w)\equiv p(w)\pmod L$, we have $i-p(w)\equiv h-1-j\pmod L$. The $h$ copies give the claimed residues without repetition.

## Interleave the cycles

Construct a cycle $`C`$ of length $`2M`$ by setting $`C_{2i}=A_i`$ and $`C_{2i+1}=B_i`$ for $`0\le i<M`$. Every length-$`2n`$ window of $`C`$ contains $`n`$ consecutive symbols from each input cycle in their respective orders. The $`A`$ window has one wildcard and the $`B`$ window has none.

Take any target word $z\in\Sigma^{2n}$. Let $x=z_0z_2\cdots z_{2n-2}$ and $y=z_1z_3\cdots z_{2n-1}$, and put $\delta=p(x)-p(y)\pmod L$.

- A start at $2i$ requires $x$ to match $A$ at $i$ and $y$ to occur in $B$ at $i$. Matching $x$ fixes the residue $i\equiv p(x)\pmod L$. By the residue property of $B$, there is exactly one such $i$ if $\delta\in R$, and none otherwise.
- A start at $2i+1$ requires $x$ to occur in $B$ at $i$ and $y$ to match $A$ at $i+1$. Matching $y$ fixes $i\equiv p(y)-1\pmod L$. There is exactly one such $i$ if $-\delta-1\in R$, and none otherwise.

Modulo $`L=2h`$, the map $`r\mapsto-1-r`$ exchanges $`R`$ and $`\{h,\ldots,L-1\}`$. Exactly one of the two starts exists for every $`z`$. Hence $`C`$ is an order-$`2n`$ single-wildcard upcycle of length $`2M=qL^2=q^{2n-1}`$.

The use of interleaving and deletion of a zero from $0^n$ also appears in the ordinary de Bruijn order-doubling method of Mitchell, Etzion and Paterson. In the construction above, the lift of the supplied $U$ determines the auxiliary cycle, and the residues are measured relative to matching starts in $U$. [*A method for constructing decodable de Bruijn sequences*, §II](https://etzion.net.technion.ac.il/files/2016/02/P42.pdf)

## Binary orders

The order-$`4`$ seed `001*110*` has cyclic windows `001*`, `01*1`, `1*11`, `*110`, `110*`, `10*0`, `0*00`, and `*001`. Replacing each wildcard by 0 and by 1 gives the 16 four-bit words once each. Iterating the theorem from this seed gives all orders in Conjecture 9.1. The seed appeared in Chen, Kitaev, Mütze and Sun, and is also given in Example 8.5 of Fillmore et al. [*On universal partial words*, §1.2](https://dmtcs.episciences.org/articles/3690) · [Fillmore et al., Example 8.5](https://link.springer.com/article/10.1007/s10623-026-01841-x)

For this seed the rotations give $`U`$ as `0*001*11` and $`W`$ as `0000111101001011`. The order-$`8`$ cycle interleaves eight copies of that $`U`$ with four zeros followed by four copies of `000111101001011`.

For necessity, a single-wildcard upcycle of order $n$ with $s$ wildcards has length $L=ns$, since every wildcard belongs to $n$ cyclic windows and each window contains one wildcard. Thus $n$ divides $q^{n-1}$. For $q=2$ and $n\ge2$, this requires a power of two. At order 2 the only candidates, up to rotation, are `0*` and `1*`. The two windows both match `00` in the first case and both match `11` in the second. For odd $q$, the same divisibility rules out any single-wildcard upcycle of even order. [Fillmore et al., §9](https://link.springer.com/article/10.1007/s10623-026-01841-x)

Applying the alphabet multiplier of Fillmore et al. to the binary family also gives upcycles of these orders over every even alphabet. [Fillmore et al., Corollary 5.2](https://link.springer.com/article/10.1007/s10623-026-01841-x)

## Reproduce the binary checks

Run from the repository root with Python 3.10 or later. The script uses the standard library and enumerates both substitutions for every cyclic window, including windows across the last-to-first join. It checks the seed, its first two doublings, all seven order-$`8`$ examples in Theorem 3.1 of Fillmore et al., and a doubling of each of those examples. [Verification script](../code/verify_binary_upcycles.py)

```sh
python code/verify_binary_upcycles.py
```

| Order | Windows per cycle | Distinct matched binary words per cycle |
| ---: | ---: | ---: |
| 4 | 8 | 16 |
| 8 | 128 | 256 |
| 16 | 32,768 | 65,536 |

To save the order-$`16`$ cycle obtained by doubling the order-$`4`$ seed twice, add `--write-n16 upcycle-n16.txt`. The file contains 32,768 ASCII symbols. Its SHA-256 digest is `c40e227807b0831eb0900a923d87bd27275fdb5bbd9537db1a4ce5e7aff4bcf0`.
