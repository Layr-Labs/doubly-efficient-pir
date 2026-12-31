# Numerical certificate for the joint bounds

The protocol is specified in proof.md with root.md, hidden.md and rates.md. All finite tests use the rational inputs there and in the two column ledgers. The two parts of the ledger use the same column order, even when a group crosses the file boundary. All decimals used as inputs are exact. The interval rules of proof.md §8 suffice to verify the inequalities. Intermediate upper and lower bounds are for checking only.

## Routing and local guards

At the five mixed knots define $b_2=.876-D-\rho$, $b_4=\rho$. The next columns give the minimum pair completion rate $2b_2-D-\kappa-.075+\omega_4$, quartet completion rate $4b_4-\omega_4$, spare slack $\kappa-.02-\omega_4$ and control slack $.9242-D-\kappa-\kappa_C$.

~~~
D b2 b4 pair quartet spare control
0.09 0.786 0 0.932934327 0 0.454065673 0
0.11 0.610101308 0.155898692 0.519320912 0.623594768 0.495881704 0
0.13554 0.419577614 0.320882386 0.076022075 1.283529544 0.532593153 0
0.15756 0.27544 0.443 0.021554299 1.48893 0.276765701 0.00010595
0.19 0.296 0.39 0.02152 1.24898 0.28548 0.0001
~~~

Each constraint is affine between knots. The pair slack exceeds $.018$ and the source plus both group lists use less than $3\ell$ eventually. For the quartet count, $4\lfloor b_4\ell\rfloor-\lfloor\omega_4\ell\rfloor$ is nonnegative even close to the first mixed knot, since $\omega_4$ vanishes through the fourth positive knot and the later intervals have uniform positive slack. The spare cut is independent of $r_2$. In the controlled layout $0\le D+\kappa+u_2-\omega+iD\le.634$ on the applicable intervals by checking both ends and $u_2=0,.075$. This uses $i=1$ only through the left limit at $.09$. The floor definitions give $d\le C\le d+k$. The maximum $\kappa-\kappa_C$ is $.4989$ and the least $\kappa_C$ where ordinary quartets occur is $.1176$.

The last-interval slope bound in rates.md covers both discounts, with one $-iD$ at stage two and one $-D$ inside $-\delta_2$ on the exceptional mixed stage-three branch. Its stated bracket is $22.922<25$. The cap loss and the mesh of (19) are therefore below $2^{-35}e$. The remaining transfer count is $1100+53+100+38600+10000+4(1100+53)=54465<2^{25}$, used with $Q_0=2^{50}$. The density error comparison uses $20(.0034)/\ln2>.6165(.15)$.

## Width computation

For each ledger record, take the line from its $dLM$ key (111 in H). The symbol-dependent part uses $q=P\mathbin{\rm xor}W$ for the two arguments in $V_{uPW}$. For example, when $r_u=1$, let $v=v_{0,1}$, $w=v_{0,2}$, $p=P_F$, $r=1+\lambda$. Then
$$
 T_{u0}=\mathcal L_r(v+\Phi_\lambda(w)-\gamma/2,\Phi_\lambda(p)+\gamma/2),\quad
 T_{u1}=\mathcal L_r(p+\Phi_\lambda(p)+\gamma/2,\Phi_\lambda(w)-\gamma/2).
$$
For $r_u=2$ the two terms reduce to
$$
 T_{u0}=\mathcal L_r(v+w-\gamma/2,\gamma/2),\quad
 T_{u1}=\mathcal L_r(2p+\gamma/2,-\gamma/2).
$$
Substitute these in (26) with the recorded $b_*$. In units of $10^{-9}$ the following are respectively the ceilings of the maxima of A-band $A_1$ for $j\ne2$ and $j=2$, the maximum A-band $\sigma_j$, the maximum $t_u$ in both bands and the floor of its minimum.

~~~
221288893 237796789 376222521 917249313 473661203
~~~

The ledgers include $26\cdot18+27\cdot9+4+2=717$ records and four comparisons each. The smallest margin floor is 31 in $10^{-8}$ units, at 4R0/0/3/0 for symbol 2. The loss $2^{-35}+10^{-10}$ is smaller. In particular the H branch uses the three-stage terminal charge, and both mixed densities are priced separately through (22).

## Root certificate

Each integer below is the ceiling of $10^{14}\mathcal L$ on one unit cell. Within each trial and bit group the order is increasing symbol, then increasing $(h,s)$ among $(0,0),(1,0),(1,1)$ and then $X=0,1$, omitting cells assigned to other groups.

~~~
trial bits cells
0 00 91257491562279 91257491562279 91257491562277 91257491562277
0 01 85991091925397 85991091925397 85991091925399 85991091925399
0 10 109992314872887 109992314872887 109992314872889 109992314872889 109992314872891 109992314872890 109992314872884 109992314872883
0 11 104725915236001 104725915236001 104725915236002 104725915236002 104725915236004 104725915236003 104725915236000 104725915235999
1 00 91250213053197 91250213053197 91250213053202 91250213053202
1 01 85959009860071 85959009860072 85959009860066 85959009860066
1 10 110024394848252 110024394848252 110024394848251 110024394848252 110024394848248 110024394848248 110024394848255 110024394848255
1 11 104733191655121 104733191655122 104733191655128 104733191655128 104733191655121 104733191655122 104733191655124 104733191655124
2 00 91035146614155 91035146614155 91035146614146 91035146614146
2 01 86003341991663 86003341991663 86003341991672 86003341991672
2 10 109974673509526 109974673509526 109974673509521 109974673509521 109974673509530 109974673509529 109974673509522 109974673509522
2 11 104942868887039 104942868887039 104942868887037 104942868887037 104942868887043 104942868887043 104942868887031 104942868887031
3 00 91023805366561 91023805366561 91023805366556 91023805366556
3 01 85963390425164 85963390425164 85963390425168 85963390425168
3 10 110014636629363 110014636629363 110014636629365 110014636629365 110014636629370 110014636629370 110014636629357 110014636629357
3 11 104954221687962 104954221687962 104954221687964 104954221687964 104954221687969 104954221687969 104954221687956 104954221687956
~~~
The maximum opposite sum is $195983406798290$. Thus the regular and cutoff branches have price at most $.97991703399145$. The two other price bounds and the curvature tests are in §8. In (15) the exact claimed inputs give a left side greater than $1.77696\cdot10^{-12}$, larger than $50/10^{20}$. The reserved difference $\alpha-A_*=10^{-12}$ absorbs the uniform subexponential factors for all four online and client envelopes. Section 9 charges each operation and uses the same layouts for storage and setup.
