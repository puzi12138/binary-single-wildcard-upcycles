# 单通配符环的倍增与二进制分类

[English](README.md) · **简体中文**

本仓库收录关于单通配符环的完整证明。单通配符环是一种环形部分词，每个长度为 $`n`$ 的窗口恰有一个通配符，而字母表上每个长度为 $`n`$ 的词恰好匹配一个窗口。

## 主结果

对二元字母表，给定 $`n\ge2`$，单通配符环存在当且仅当

```math
n=2^k,\qquad k\ge2.
```

证明给出了显式的阶数倍增构造。更一般地，只要字母表大小 $`q`$ 为偶数，任意 $`n`$ 阶单通配符环都能构造出同一字母表上的 $`2n`$ 阶单通配符环。

四阶基例是 `001*110*`。反复应用倍增构造，就得到所有阶数 $`4,8,16,\ldots`$。必要性来自通配符数量与窗口数量的整除关系，充分性来自提升到 de Bruijn 环后进行交织。

## 文件

- [英文完整证明](proofs/binary-upcycle-doubling.md)
- [中文完整证明](proofs/binary-upcycle-doubling.zh-CN.md)
- [标准库复核程序](code/verify_binary_upcycles.py)

程序复核基例、若干次倍增以及文献中的八阶例子。程序只核对有限构造，解析证明见正文。

## 结论范围与来源

二元分类处理的是单通配符、diamondicity 为一的情形。它没有分类全部 upcycle，也没有分类所有字母表大小。定义和开放问题背景沿用 Fillmore、Goeckner、Kirsch、Martin 与 McGinnis 的工作。倍增证明写在本仓库的正文中，并使用 de Bruijn 环的交织方法。

- [Fillmore 等，*The Existence and Structure of Universal Partial Cycles*](https://link.springer.com/article/10.1007/s10623-026-01841-x)
- [Chen、Kitaev、Mütze 与 Sun，*On universal partial words*](https://dmtcs.episciences.org/articles/3690)
- [Mitchell、Etzion 与 Paterson，*A method for constructing decodable de Bruijn sequences*](https://etzion.net.technion.ac.il/files/2016/02/P42.pdf)

更多课题与成果见[数学研究目录](https://github.com/puzi12138/math-research/blob/main/README.zh-CN.md)。
