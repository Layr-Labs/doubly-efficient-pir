# Exact fixed parity spaces and field widths

The following list gives the rows of each
generator of $P$. Each token is a hexadecimal
integer split after its high 16-bit word,
with a colon separating that word from
the low 64 bits. Coordinate zero is the
least significant bit. Use the rows as
listed. A zero high nibble need not be
written. All row operations are binary XOR.

## Dimension 24 on 80 axes

```text
da41:181e0df0aec05f9c b1b5:eebab1fbe35d302d 1572:fa3421995f89771d
75a6:ddaa5edf9e4803ee 98bb:6030cde0d9b03f1c 19b5:84f9c9fd51a6ec61
1703:9376374111500c79 307a:64412685560a1c5a 409f:447818b7b5fa56a7
4573:97d84f908a07e0bc 18d0:a67a87d7edfc923 2039:9269644810a71ec9
c104:6176824d38efd123 d7fa:22586654b5448aee 7056:3a7c99108ae901c2
ffb1:2b9922630f556b16 4d77:89c545afa1a229f4 9e8c:36593cfe97708902
c0af:302d19945413971e 3e94:56917bc300c7b54f c6:f3bf5c0050ba1f24
3450:99e7969887089cff 53c6:5c3f1d111fc142f5 1584:6d75eb19e10370ba
```

## Dimension 23 on 78 axes

```text
1b6a:672636a6d9470a13 1c87:1818a19d4fd6c646 3e4f:548b041f4152d32
1ad1:e82d4c3042e36002 2731:8c9a35368434a865 1d6e:e219a8cf7d22804a
258a:ae634a9f521cb484 2aec:64bd41f8fd3f5b47 2a36:af6136255ab651df
339b:8465de19f6d6a518 3652:822d184ebaabaa5a 3b4a:3c128c3857b89134
4eb:105aef35d19beeb8 3f98:14a36a1a922ef7ff 3ba8:4f8fce637c3c1aae
356:d2cc6c88fe6309f2 2967:c9163e79f2cec118 31ab:418f023217c7276f
143e:adcaf5a572b7d7f5 2a0d:44fa4696b50b0516 f12:ed8009d589030b0f
306e:fbb4fd3485abc50 dc4:820551e27329554
```

## Reproduce the exact moment certificate

For a listed row array $R[0],\dots,R[L-1]$
use this finite integer calculation; it is
a reproducible certificate recipe, and
uses no database bits.

```text
weight_counts[0..K] = 0
word = 0
for j = 1 to 2^L - 1:
    i = index of the least significant 1 bit of j
    word = word XOR R[i]
    weight_counts[number of 1 bits of word] += 1
assert weight_counts[0] == 0
assert sum of weight_counts == 2^L - 1
numerator = sum(weight_counts[w] * 3^(K-w) for w = 1..K)
assert 10000000 * numerator < 3^K
```

The recurrence visits the nonzero row
combinations in binary reflected Gray
order. Zero nonzero-combination hits
establish rank $L$. Exact numerators
and denominators are below, with the
binomial upper on the number of
orientation keys in the last column.

| $(L,K)$ | Numerator | Denominator | $\sum_{j=0}^L\binom Kj$ |
|---|---:|---:|---:|
| $(24,80)$ | 11954377246042335112723943533503 | 147808829414345923316083210206383297601 | 272925444009886952572 |
| $(23,78)$ | 1589494806016221787196103896967 | 16423203268260658146231467800709255289 | 57090315052346522928 |

These are fixed integers independent of
$p$ and $n$. Even generating this
finite verification table when needed
takes only a fixed amount of bit work.
The larger inherited $(L,K)=(24,93)$
binomial upper is 16355139442478138666539.
The present comparison is on the
explicit proved orientation count
upper bounds. The raw memory saving
is exact on full growing components.
The earlier raw layout includes the
axis set of the all-zero prefix and
at least one different set. Indeed
its moment $D(P)<1/3$ implies no
coordinate unit lies in its parity
space. Some prefix word of its
orthogonal code therefore has a one
in the first $L$ positions, which
cannot give that same axis set.
Each array at a full cube has all
$s$ true bits. The present raw role
stores only one such array.

## Exact entropy-width strides

With the rational log intervals in
scalable-packed.md, both lower and
upper endpoints for $q\log_2(2^b+1)$
lie in $(e_b-1,e_b)$ at each row below.
Multiply the ratios by the positive
rational log-2 bounds and compute by
cross multiplication. The listed
strides therefore pass the width test.

| $b$ | $L$ | $e_b$ |
|---:|---:|---:|
| 1 | 24 | 26591259 |
| 2 | 23 | 19477745 |
| 3 | 23 | 26591259 |
| 5 | 23 | 42315445 |
