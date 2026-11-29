# Fixed generators for the finite rank tier

Entry \(@s\) selects generator row \(s\). Each column is one
base-62 digit for \(d\le5\), two through rank eleven, and three through rank seventeen and four thereafter, in
coordinate order. A leading plus appends columns to the previous row.
An exclamation mark encodes the complete row as one base-62 integer,
with successive \(d\)-bit columns from least significant to most.
The two offset counts are base 62. An equals sign uses the repeated
count as a raw upper bound by the union bound. The integer column uses the lowest parameter
bit first. The first \(h\) columns have rank \(h-r\); their
orthogonal check space has rank \(r\). A column permutation
preserves raw counts and may change the primary or suffix rank.
Setup uses the listed columns. The client and raw server enumerate
and sort the distinct raw offsets from this same generator.

## Counting distinct offsets

For a parameter subspace \(V\le\mathbb F_2^d\), let \(j(V)\) be the
number of generator columns orthogonal to \(V\). A raw offset mask
selects an arbitrary subset of these columns if its parameter
annihilator contains \(V\), so there are \(2^{j(V)}\) such masks.
The failure set of masks whose annihilator has positive dimension
therefore has exact cardinality
\[
 L_0=\sum_{\substack{V\le\mathbb F_2^d\\s=\dim V>0}}
       (-1)^{s+1}2^{s(s-1)/2}\,2^{j(V)}.
\]
For an annihilator of dimension \(k\), the Gaussian binomial
identity \(\sum_s {k\brack s}_2(-1)^s2^{s(s-1)/2}
=\prod_{i=0}^{k-1}(1-2^i)\) gives the indicator of \(k=0\).
Thus the positive-dimensional sum counts deficiency once.
Enumerate subspaces by reduced echelon bases, filling only
nonpivot positions to the right of each pivot. Subtract the
weight of the OR of their codewords from \(q\) to get \(j(V)\).
The repeated count is \(\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\).
Every row has \(L_0<2^q\), hence a full-rank mask; \(q\le104,d\le21\).

| ID | Cube dimension | Low height | Check rank | Generator dimension | Distinct offsets | Repeated offsets | Generator columns |
|---:|---:|---:|---:|---:|---:|---:|:---|
|13|12|7|4|3|3k|4O|!O4sOvj|
|14|12|8|5|3|3k|4O|!xZ5fdi|
|15|12|9|6|3|3k|4O|!xZgt8M|
|16|12|10|7|3|3k|4O|!10K4gVO|
|17|13|7|4|4|DM|I4|!K7at4UwZ1|
|18|13|9|5|4|DM|I4|!8Cz0mLbon|
|19|14|7|4|4|IK|Nk|!4q28fyqa39|
|20|14|9|5|4|IK|Nk|!3jq07rYed7|
|21|15|7|4|4|Om|Uy|!1BVyOnVdOxH|
|22|15|9|5|4|Om|Uy|!JvWeEUgUPZ|
|23|16|7|4|4|bg|jQ|!LN1LhshvwGZ|
|24|16|9|5|4|bg|jQ|!EKRXe9ynmsD|
|25|17|7|4|4|uW|144|!3XB8SoiW73pb|
|26|17|9|6|4|uW|144|!1v7shFFjZHo1|
|27|18|7|3|5|3Ge|4GK|!OqkybLeWj9K7Acd|
|28|18|8|4|5|3Ge|4GK|!1XyYhJsek47nP77n|
|29|18|9|5|5|3Ge|4GK|!1b0ARZ4g6D3BNlqR|
|30|19|7|4|5|584|6OW|!QxYMDi3V2VKSdYDj|
|31|19|8|4|5|4tY|680|!nn4TSAwUMs6wOtbr|
|32|19|9|5|5|4tY|680|!kcjzgT2kKaCIU40d|
|33|20|7|4|5|7WS|93o|!IBRH3VRI5EnfIDiTL|
|34|20|8|4|5|79i|8f2|!JOafSXfZ8P63BQcQ3|
|35|20|9|5|5|79i|8f2|!EqIgUfcICFKTwthQf|
|36|21|7|4|5|AgO|CWm|!Axx8CuPrQzCGjfvtuF|
|37|21|8|4|5|ABQ|Bzk|!AW1HRehjjVnAqDjbSZ|
|38|21|9|5|5|ABQ|Bzk|!7iMgIpsEkB1FuBVAiX|
|39|22|7|4|5|EsS|H44|!3fqsE37wYizwggZafB5|
|40|22|8|4|5|EVi|GfI|!4qvZ4FPUEbKs1W2y4Fr|
|41|22|9|5|5|EVi|GfI|!5Rq4ALldlx6G3nknHi5|
|42|23|7|4|5|L8m|Nk0|!3cMFCZtq6EBbaSnrHT6J|
|43|23|8|4|6|tKd|16KP|!1XIlF00yfKXqYPHFSudKPzkN|
|44|23|9|5|5|K0c|MXg|!2SRv6B3PAQVLz1wP1DVh|
|45|24|7|3|6|1G5r|1Vlh|!18AmOBdadJL6141dtpEIIV7sr|
|46|24|8|4|6|1G5r|1Vlh|!1ngZTbQof6ooP8jKzHlv2UfcZ|
|47|25|7|3|6|1lqV|24fJ|!1cdpvVwNiEcE5HKGt8ldWt8S1j|
|48|25|8|4|6|1lqV|24fJ|!1tfBGV9XbBckyA6xEQTlTYm61n|
|49|26|7|3|6|2UNX|2qsj|!26kvPPWZ8KNg3uIvPychHI4vRON|
|50|26|8|4|6|2UNX|2qsj|!1siUbNkjjVxd6B7bt2eYkJyyNUd|
|51|27|7|3|6|3SaB|3tLd|!1ief1q7SWGeWvPtcr1nmEMArj3Cl|
|52|27|8|4|6|3SaB|3tLd|!1Hfm2VSMwTwVeEvSElqmSIcIf4wJ|
|53|28|7|3|7|Dunk|GnFQ|!UiqGxNHrWhP1npRATwiOFQKL0ObI3h0NX|
|54|28|8|3|7|DGJk|G0Ia|!QQVum4MTj50qDHnRUjaLVLfxNrfil7oil|
|55|28|9|4|7|DGJk|G0Ia|!cEITi8O73bG48tH40qhyI9shB003cqGC5|
|56|28|11|5|7|DGJk|G0Ia|!YmMODrA6rLvOafDK4cJZzoJh1eRbJjJQo|
|57|28|12|6|7|DGJk|G0Ia|!R7cfzBvOkXtdn61HV3ui0imqko8v8wlzS|
|58|29|7|3|7|JytE|NTwu|!PwejMKsbQs5LafHhUHOK5i6IuMdXWKEUhP|
|59|29|8|4|7|KkKi|ONlY|!1KoOTXicztvl7GmqShSI2chwaUrrC5vdDwF|
|60|29|9|4|7|JytE|NTwu|!1OrkGonGJ9tv81ReUHfaaX013zLMgeFejyX|
|61|29|10|5|7|JytE|NTwu|!19tUFhwAViIv82r7dtcp1m7E47Op933THhu|
|62|30|7|3|7|Tgd6|Y7vc|!2HfU5MtSq8w1dKyUh2IMfTW9m89jgx3kPSyT|
|63|30|8|4|7|U5y8|YYOu|!hTCIC61klwyMRKXPAWBadJ5dcwwPeNiNwjH|
|64|30|9|4|7|Tgd6|Y7vc|!1rmjmDHnPCv6e1xy8lKQyWr11bOJpV1jMuMP|
|65|30|10|5|7|Tgd6|Y7vc|!27NKOWqMEwBOQpLerk00vCGL2XJ7T52VSfcl|
|66|30|12|6|7|Tgd6|Y7vc|!QEPvnNPvTpRgFksmWPwBj7z2Inj4E2FpuPL|
|67|31|7|3|7|hWuW|n5tY|!5itj8Hytu7EUFbEV3IrKjD1hDqhSrRJvoxNut|
|68|31|8|4|7|hklU|nGEa|!4vUS95TJ9L987t0u5vKZWW8CJos5lIt5wEV79|
|69|31|9|5|7|jDdI|oqie|!60xVdMddUxr9V0tbwjvicCOefkr0ZpoW6ypsf|
|70|31|10|5|7|hWuW|n5tY|!1qjFOr4D0eIE0CjWmALpR4NmopADduGpfcxi7|
|71|31|12|6|7|hWuW|n5tY|!3ies06EZV4ZCICSwvSOZy5NxmDXBkwuzyQkZB|
|72|32|7|4|7|187No|1FbWK|!ANFrSqCR3WhxFGdj7YPCyjTiZ19u1SzKjZdZ0V|
|73|32|8|4|7|10swA|17hEO|!5Ke0VSPsUblX5kgyZcwS8dBf29zXDrjRgBVh4h|
|74|32|9|5|7|12A76|1905I|!AqAra7H0xW01H9rJ0ujaSvWz2eqgVMA8e6CGU5|
|75|32|10|5|7|zkSG|16Wq8|!7EAduk4BRLYrmrMcdgjm4Y3vjR3vrLTY62GIh9|
|76|32|12|6|7|zkSG|16Wq8|!4pa2XlYRaqJ6fW8k01L21LuUgIhZvz7Rhx9JGP|
|77|33|7|3|8|3cGo6|4DkYq|!3ocmozFPi2Zfo7VhrpzGdZgvc2cmCscivL7ypaczsVnjP|
|78|33|8|3|8|3WZDM|47fUG|!3M1Xihw75FT66eOh1oYCIPzFAx6JitLBpMBd8iGulzqTv|
|79|33|9|4|8|3cH86|4DkYq|!3bQNTSirFamnr7u9A15AFiALigECb8MAUwr7SkkZHWRlF|
|80|33|11|5|8|3WZDM|47fUG|!2odKl43gyta7pBiiiY2ZP1LNeCbDrkUFdkTuj3bL6MwIU|
|81|33|12|6|8|3WZDM|47fUG|!3G5Bdh6YSaEICLYqM7MDBnxE2t9aCMrt1I13b1XhVdv0V|
|82|34|7|3|8|5A1qC|5uUrY|!Aozh1n2lloGnQZitCOQCyetMSeiS6thurVkvYrFixrTJ51|
|83|34|8|3|8|553S8|5p80e|!GISpnoi7nyEY1ZqqNt7Iylklu4taJNEmgylMq9AW9lr2G7|
|84|34|9|4|8|5A1qC|5uUrY|!FF1PwkWhZMWiyHzSOrIUEfvqvsorzE33GysKI2TeRhxqwv|
|85|34|11|5|8|553gy|5p80e|!Ed9LW1uaBLNtZJMS0lxwMwkxlIvg2rZwzkJ4LpeECJvac6|
|86|34|12|6|8|552zU|5p80e|!F67DzOMQHbRPwxRdERIV08iEGWuSE6vkzHFeqOxredaDSY|
|87|35|7|3|8|7QQxm|8M6PA|!ZRWTa5lD84SGZcZf6VCvoB9NewzTOUn4fnJIqdClXaeashf|
|88|35|8|3|8|7BGLE|85zqS|!13elnXw8nTKaybIEUomteOUwt8kMvdgHvcK0ZXIZd5h8DJt1|
|89|35|9|4|8|7QRHm|8M6PA|!Y1fw3MTI6tMKaZGFAu4nRvrhjqzyvxUPNWiiWwDEpnX15ky|
|90|35|11|5|8|7BGLE|85zqS|!JtfFCfQz4jIPKXZDp9whrvxtIeie76WH7QfbRpVgRGS1PxC|
|91|35|12|6|8|7BFmO|85zqS|!HZMz49EhK2VNJ6pl7bDwX1FngxVW0htgf1M44p2cLmM2fjK|
|92|36|7|3|8|AWrrm|BftNg|!2Oak26Z2HMPxeuze2Jg4YdL7pyXT8HkRUu4xYZmZAI9s1FCup|
|93|36|8|4|8|BBTym|CMdou|!wqAF1MMOG0UsIGj5nq7nLCnvzh0XWItA4SwhdJWFFSHMx3bT|
|94|36|9|4|8|Ad5HU|BmMxk|!2xt4zyVrN9CBlYNK2upGvTr21NamSijSWWZKMQALHcaAASDx5|
|95|36|10|5|8|B0I18|CBBlA|!2KxM0QLzREvvt3wgeNTK9fYs6oAYvIfNkAq6qRX6bkLL8zXI4|
|96|36|11|5|8|A40Sy|BBTDE|!3pkWmAvX25GBd93AudDrqZzCqwJJrdm57Ckx7lVtdi9pRJVJa|
|97|36|12|6|8|A3za8|BBTDE|!3ke2Gh79YTr69vf5o8w1Vc1VWDyWo0yPaOqSl7YcSY8k0faZi|
|98|37|7|4|8|GxpYy|IWm4e|!DoUwQrm7H58rBVmhZ7t394nCvkWUkToyZhDCSLJqht6hYDXPxD|
|99|37|8|4|8|FhtJQ|H9Jzc|!3Zoa2hsdfLMdDR7MgpQPQQTjJC6JE1M2EUMk8Qp5tBG9OL64Ep|
|100|37|9|4|8|EtHEu|GIQD2|!CVTUB3dnTSHCwbp8QKLJLRiJTiCJDBCdIT7QzaOjgykpN5mnRU|
|101|37|10|5|8|FJYFM|GjXeq|!DTGN2nmfnv75er3n6BR84YgrCXJwrl9tKZ3r4V908WJPpYoBvX|
|102|37|11|5|8|EtHEu|GIQD2|!9LDnU6MaYYorVSADzYbDPM5YAptCyQnuIjoaf8xJLkgmGE9rBS|
|103|38|11|5|8|M5s64|NrGb2|+47|
|104|39|11|5|8|Wdro8|YrdSa|!5BxO5cqakpmCpwA5rMH5bSJaq5C8KghltjCs17hRULivAMooRf9co|
|105|40|11|5|9|2MtgCm|2ah7se|!4R03ywGAfP0U5IbgMp0NbUod7bxYhIJu6DV8awxLmCG7AqgIBsr7VDtcOal2Q|
|106|41|11|5|9|3PGfAi|3gU3m4|!B7koBLKfvegNTz8ViU9cNjfJ3DWZHtVFdzNTk5lyfm1F1zYssCvOKgfcOt1HIg|
|107|42|11|5|9|4taLTU|5F7PV2|!4C9VVwlDxU03VF9tB2FKoHc2M04SxFMtITIB2ne9yL6zLkDxU6ptlCp2FvIv4Kva|
|108|43|11|5|9|74XmPk|7VJeeu|!WxuTWPF83L5GJ995sYH7uHShgxdDXIfkFFZCpGC5cBSmJu0A4V17nG186CGTmjIzi|
|109|44|11|5|9|AUVTtw|B2MmDA|!6fSrZXRbU2lwYNenXcFh1Vim5lL3xsuNJT1VunbaoFVWCiRD7mlfdHMqamSaX1gg42s|
|110|45|11|5|9|DuN3JM|EYlnou|+48|
|111|46|11|5|9|Jxkhzw|KldGEa|+6t|
|112|47|11|5|9|Sf6n1Y|TfJFlA|+6f|
|113|48|11|5|10|1wOhjzo|22MwxHc|!8BKdbw6XHQsieNXeI99C2irkEMYqv6fTYA6kB20KqdVGNQjXhggByegqWirNlyN5Cz94eNShfyQ4nhFLe|
|114|49|11|5|10|2bNTRV6|2iaZlbc|+8G|
|115|50|11|5|10|3immK0y|3rjw2r2|+9C|
|116|51|11|5|10|5MvDF6C|5Y46zKa|+G9|
|117|52|11|5|11|LBxQYTM|MCQ8NcG|!7eYIQCn4svzIOWl15uDJvWhqGOImXs0J72lAah6L7D6mWzTRsyqzDfk3eNMlFLUS58W7nRetqGWyZVJmpRxfu2au6e0TM6GQ|
|118|53|11|5|11|SuPRhfM|U8hENn6|+GW|
|119|54|11|5|11|ft9eH76|hQsoEQi|+Sv|
|120|55|11|5|11|yYKXpOG|10UC5OHg|+A9|
|121|56|11|5|11|1PoMDmjc|1SEMXvX6|+0b|
|122|57|11|5|12|=|5icb6Nyy|!PDesUlGoKRq66ZBxDuiDTK2nhjY8JdkmQDi8Xc3hRzhwRmcNGYB1kCj6HfN4o9ivXPDBZN5Hl8pC9dPkGvusgMnGIGg4WcN19hQ8AXdcg1rR5jhnagk|
|123|58|11|5|12|=|7orQ8eVU|+0X2|
|124|59|11|5|12|=|BH1oOZMW|+00E|
|125|60|11|5|12|=|GE1PGB9s|+0qH|
|126|61|11|5|12|=|NMH8vCPg|+07a|
|127|62|11|5|13|=|1UbfHj0To|!2eQAngcdludTZzQ0pTKAMrrRPKpYNSpq3IgTQp8mkJUCUMUHUxgJMtGFDQZBrfs9NtRoujvAu9S3HrpjlJqWfFI6t8FdX6tDTTqHyivRENNKybBUnL3PBObQDQP34AIau81a6mdG|
|128|63|11|5|13|=|22O5n5HpQ|+144|
|129|64|11|5|13|=|2xKDs9oTw|+1Dl|
|130|65|11|5|13|=|4ILDZx1Ki|+0IE|
|131|66|11|5|13|=|6FsUhpQTw|+1tB|
|132|67|11|5|14|=|Nuz4Jm22C|!1GyQftW1TpDTA4jlSaT2MGHG4l5Np5COQiGcwLuyDMy4ZV1BlbqYXpRHQkj1cqtlJWn5Dc3samfrT6m91b3guZWYvm3LaSj3WeMN6q3Rf9JmgsVgMqtKBaWNboEhf4nzuiFCPX5keREHFU9faXvLmy35svUaOo|
|133|68|11|5|14|=|X1kypJdx2|+288|
|134|69|11|5|14|=|m3daL96wK|+1bP|
|135|70|11|5|14|=|17wUhVLm3U|+3PR|
|136|71|11|5|15|=|4EKmDUVf0K|!SSTN5BARum6wHNIYT0zzMzOQEWua1pOWzT57JCzBJPvSGjqqPAEfmCbqfy0ZiPMUEChfOaMp9enaRYST3z3Y7O3vAFZDfSXzAIrxtBWhioeon5yVkwKrugu5Z7Mlaj03eHtq9OolXYPjoXGsZmplfu9LxsrvJRdtX9lJ9sIvrH4WYiuUE1i|
|137|72|11|5|15|=|5sFz2tQFhw|+4GG|
|138|73|11|5|15|=|8XbSCswmmG|+4K8|
|139|74|11|5|15|=|CQMetJnPWK|+135|
|140|75|11|5|15|=|IB7NtUIYme|+1wp|
|141|76|11|5|16|=|14OluBa817g|!dKD1TcKjm3Qn8aZfGdNMIXny1APWqAGKAps09HGupGInuFoUCkubI1VrQTVgB2EIlrx8huX1PEmgQYzgrJ2l7NFDHxWzwgy2WMRkQoPyIPtZ76TaXyqWMjiU2wSomejmXwFGsoJcwYxTBXfsWRtbQtLpVqAPXhqEjWRYZ96fAx337ENQwpECCDsAvrTDeDOfA4djDoDRm4Is|
|142|77|11|5|16|=|1UtDtg0xcsi|+8WW|
|143|78|11|5|16|=|2BmnwNewaEy|+CSj|
|144|79|11|5|16|=|3CO3v78BooK|+Alm|
|145|80|11|5|16|=|4gWKQwnmkhE|+DFE|
|146|81|11|5|17|=|GtdLLlp0PEe|!2iey7EP4A9cvBSh89rhYoX2IRBEqloxfLnVi2MIcRGPljYVR37BZFdYaK1lhj4bfRBoSFpWAP6WKkOIqcWH4r5LQ6I9TMW6k1a8ZPDLM3fBn1mamXFiCIX1ZI4PC7gXoTq4lbMychdYXsZxNhVFjsqSknFTKJII1ZSwhRl8me6dQY7Wyh6ohSkv7DgQJFMJ0i6RaC0VmVnRBtNKwohfVxsk7zpSkMltiX1xklyxm|
|147|82|11|5|17|=|NhkT2xB2lKi|+H32|
|148|83|11|5|17|=|Yigev0yy8um|+1qY|
|149|84|11|5|17|=|opZyLZ2tVTs|+4M7|
|150|85|11|5|18|=|2whwLE0nEqdU|!HNcsoGsD8CFsKqVQa9tcmxqbU5gUoD08QHyTWBlZglLnjeuVqkvptj536NhU6FjkYtkDLfBt5uGWO2LLQXetMcrdwBWgfczvt69XJkCUfZGwgepjkWNDrD95OzIiMlnWww9k4mMxcSlf964uPdP4nzgR1mSUXNwnq0imvBSWBjcYhQuz7zX5up5Trh8qjNEa7wIJ9mEzCEzFFObUl3UyP3dW0uoqAXoAACbXbVDDJMVQfuh2oaLs5kJNwlbBaxSOg|
|151|86|11|5|18|=|497vApImbU0m|+0Y64|
|152|87|11|5|18|=|6575QprMEtCi|+143p|
|153|88|11|5|18|=|8vnDda6kPblo|+0WBe|
|154|89|11|5|18|=|D7KBqRB7QIue|+0lnM|
|155|90|11|5|19|=|ksyYofr8JmNc|!1LI7Yw7ZWufVWTmtaEI0YXCfxO4H0CC3GFKQcT2GDOjelbcFUwEqmhA029AMi8eVKUTv0jxVQoxX7Tuo7IvFlNok2eiZG8CwmeOEPTJemDo9LpmYZXJ5PBI7pi4PNQRuwILhJkN0f0xS1RKhanQXVp0tLvJne0BT8fOQHDXaWsAvqmj1DVNK0wE5i38rDwprj2PrLa8bvxeJ8lRWfLao107s6TYh84RdPXN7PmIHXZfWBQ4IZKcr1IxTJHEaL36IXKnxIJqE0KLn9flFulStfu6MLVHpk510|
|156|91|11|5|19|=|14BZwjoa6mToG|+16C8|
|157|92|11|5|19|=|1ZFGsaY2iCoAi|+261G|
|158|93|11|5|19|=|2Ij3RiSQtVwBs|+1n1h|
|159|94|11|5|19|=|3NhoQYt0Yqpzk|+17Nb|
|160|95|11|5|20|=|Bzl9cdU7eWZea|!7FEfRleb470q3oeYx3ElqBzH2JMqvh8U4HkTLI7Xk3CaWc40klyeMiQLNjKNlv1rKomDcfCLWodTDtGPJO7Fse6RaUV5PZd5z8RboW575KTwenitCHhyz8xZIZkBtaIztE1wp6PADK40yX56r2YYqSxI3siSIlYy1kGSgCLIdi0ZlFSTEhEtejONRn9dE5X6it3dm0mleGlXTBMxhXSf0Ur70VsVjQCMOUKknrNIAb028zfeX1CQytPhMK5ATMUoxxiXvuN7NahWg07zTiG84FiW03flbEEq4UY9PnEcAjHrofJF2VrygPFOPO7svDe|
|161|96|11|5|20|=|GyBCHqahyDYpc|+2COG|
|162|97|11|5|20|=|OwUgc9Pplg8zQ|+2Bm5|
|163|98|11|5|20|=|agr9OdgOEnsJs|+385g|
|164|99|11|5|21|=|22rgzbjHQtZjlI|!HQRy1Mdz5SslAY8yqY20jxcX1EuWWvEwmKeSmbju4YN32CBLJ28FZbRi0jyxisWC0bOmVj9HWNsF7uRlordQIET8owCTpTH8vMUG7PI4bqyd2QoSlNmJLI52iL0r46auPjhVVcdS6JLhsUBYS7VRi961NOtbfAnCUGmo1OPpvh8IMv5VyfH9OS5FdhDpCjyxgiXAHX6dOmaUYxOF4f4TIAH2FQUgNqcRPjJEmlGIHrAQx1grXaLjKT68WeKEWlZLP3aeXzTPCuJ87gCSSwcl93hvpPNn7epeXjCxILSLejdSVRz0CUYZ18DKSaCW1VeemqDv06DoF2orVLuLADD9Moc95e470|
|165|100|11|5|21|=|2uZTXMsOXgAj4a|+4OmW|
|166|101|11|5|21|=|4IJjoNF0aw9DlI|+4RM5|
|167|102|11|5|21|=|6KzGasLkytnpNw|+2qyG|
|168|103|11|5|21|=|9MF7LfqBExmXHk|+6auq|
|169|104|11|5|21|=|DnpaO7qKJbJneq|+42fC|
|200|33|7|3|8|3cGo6|4DkYq|!1aFI1ipXULctJPin4SBZJsrldT3um8QzlQK1siUGnI4bL|
|201|34|7|3|8|5A1qC|5uUrY|!DTHzEoaKp5mOCdUfYkiVeROTOoMgYTGR8G0r1wMP964pGB|
|202|35|7|3|8|7QQxm|8M6PA|!HiVpbAw19zytBe0BIOvqP3drIxLEoPtz0HLiC2h3yagttYN|

## Single-stage projected label masks

Each token encodes \(16s+w\) in two base-62 digits, a nonzero
generator parameter \(a\) in one digit, and a coordinate mask
\(P\) in the rest. Apply this option to the matching row \(s\)
and width \(w\).

3T2dr 3k4lj 414kR 4J4vn 4K4143 4n1hL 4o1jP 4p1nX 4q1143 5J23Tj 5K23Ul 5L23Wp 5M23ax 5q16oB 5r16pD 5s16rH 6M1GV 6N1X1 6O1143 6t2DXj 6u2DYF 7e3FMg 7f3FMg 7g36rH 8Q31648 8R32CGG 8S32CGG 9D21ndH 9E21neJ 9z22vYV A022vYl Al27ZvD Am27ZvT BX1KXc3 BY1KXc7 C23m7aI C38EXjL C42NjNt CYIUWRP CZ51Axi6 Ca7f6Iz D562amqE D62kWfr DbW94t72 Dc12hcB5

## Residual widened projections

For the following replacements, use the same token format
with two digits for \(a\).

640124S 6a0647 9C021oEA 9y02nMM Ak027ZxK BW011q5T C30QDqC3 C403X2UY CZ0IEM7f Ca0I4OiO D406Jzni D606FppU Da0W4XJ20 Dc0W1DeUP E401dtL EM021zCy0 F50QIoj Fv033TcrT Fw033TcrT GO0GfnZRI Gx13Q7oDp IF0G5How5 JX0t3b7Yzz KG032QDRq4 KX0DJV1 LY087Wano Lp039oiqhr Mq011DdJZ

In both tables \(h'=|P|\), \(\rho=\operatorname{rank}G[P]\),
and \(W=\operatorname{supp}(aG)\) intersects \(P\). The
projection groups by coordinates outside \(P\). Reserve each
group's zero \(P\)-slot and choose its missing \(h'\)-bit
label from the other residues. Store retained ranks, labels,
and any retained widened slots in separate numeric arrays.
Omit all fields with frequency zero on \(W\). Addresses
subtract omitted predecessors in each array.

For full rank, choose the least allowed syndrome with \(a\cdot\zeta=1\)
outside the image of the masked complement columns if that
image is proper, or the least allowed element otherwise.
The basis or pool escape check ensures this choice.
It avoids every omitted frequency. The label bill is at most
\(Kh'2^{\rho-h'}\). Widened reads are at most \(K2^{-h'}\)
when \(G[\overline P]\) has rank \(d\), and zero otherwise.
When \(\operatorname{rank}G[\overline P]<d\),
omit every widened slot. The complement-image rule never
reads one. This saves a further
\((w+1)(2^{q-h'}-2^{q-h'-|W\setminus P|})\).

Each group has a retained frequency since \(W\cap P\ne\emptyset\).
The base excess before this saving is
\[
 (h'+1)2^{q-h'}-w2^{q-|W|}-2^{q-h'-|W\setminus P|}.
\]
Also use the basis omissions in analytic-six-width.md. The replay verifies both projection stages and the final state gains.
The raw side and Walsh correction use the original generator.

## Syndrome pools

Each token starts with \(16s+w\) in two base-62 digits.
The remaining digits list allowed syndromes, one digit
each for \(d\le5\), two otherwise.

3T6 3k4 414 4I4 4J4 4K4 4VAD 4WAD 4nB 4oB 4pB 4qB 518ACF 528ABF 5JE 5KE 5LE 5ME 5X89DF 5p1 5q1 5r1 5s1 63134 6417B 6L5 6M1 6N1 6O1 6Z89AE 6a234 6t3 6u3 75JQSV 7MG 7d3 7e5 7f5 7g5 7rHILT 885 8P5 8Q5 8R5 8S5 8dGIKT 8uPSUV 9BNSV 9C6IN 9DN 9EN 9PJLMR 9gKLMS 9xKLQS 9yBNQ 9z6 A06 ABCHMN AS89CF AjGQUV AkEQV AlQ AmQ AxHKORS BE0n0p0x0z BVNORU BW35HT BXJ BYJ Bj0Y0d0o0s11 C00b0e0j0m0s C10e0j0m0s0z C20Y C30Y C40Y CF090J0O0P CW0203060A CX0203060A CY0K CZ0K Ca0K Cl0V0e0k0v0w D20o0p0r0x10 D30o0w0x0y10 D40S0g0o0x D50S D60i DH090A0H0Q DY0p0r0u0w11 DZ0p0r0w1011 Da0p0r0w11 Db0h Dc0h Dn0k181B1M1s20 E4070J0L0p1D1f EL0X0i1c1w2123 EM0A0t1q2223 Ed090B0R0X0f Eu060A0B0H0L F50H0L0Q0c0d1S FM0H0I0R0b1D1d Fd0J0U0Y0g1011 Fu0o0p0z101e Fv050z131J1u Fw0j0o1J1e1u G70Q0n0x1s1u23 GO0G0K0M0N0U0o Gf0w0x1b1j1n1s Gw12161S1X1c1k Gx05181G1U1i HE0f0t1Y1a1m HP0H0L0m1r2122 Hg0I0J0K0N0Q0p Hx0o0s0u0x13 IE0x10181J1R IF0x101I1S1v IW0U1G1R1c1s20 Ih0F0T1I1K1N1O1h Iy15191A1F1H1W JF0R0m0o0q11 JW0h0u1O1P1b1y JX0Z0t111O1Q1y Jo0f0r0s0x1b Jz0l1j2i3M3U3y45 KG0E0k1p2A2I2f2v KX0a1M1V1n2S3C3Z KY12141K1N1R1V2z Kp2K2S2Z2d3R3a L6131a1z383I3Y LH0Z0c1K393o3z47 LY091H1W2F2k3V46 Lp101l2c2z343J3q Lq0W0Y0b0o10113I M73C3L3T3U3b4547 MO141v2d2f2h2n2v MZ2V2r2t31353g43 Mq0b2L2T2f2p3V3Z N71i2j2m2o2s343f N80h102f2j2z3w NP131G1Z1j1p3a3b Ng1T1t3W3u424347 Nr0P1V1p1v202346 O8102L2r2s2t2u44 OP0c0n0p101u2p36 Og0l2P2b2j2n2x39 Ox36373E3G3M3m45 PE2B313l3m3n3u42 PP0F2W3F3I3J3K3U42 Pg0T1b1c1i1m2T2j2r Px1J292F373F3R3V QE1Z1d1e1j1v45 QV141M1N1O1Q1g2r

For the columns outside the first primary set, the replay
spans those orthogonal to each nonzero \(b\). The chosen
pool escapes each resulting space. A proper masked image
is contained in one of these spaces, because it has a nonzero
annihilator \(b\). Later stages use subsets of those columns.
Use the allowed pool for syndrome selection and omission
counts; unlisted heads use the full basis.
