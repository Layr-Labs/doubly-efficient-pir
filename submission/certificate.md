# Direct-Audit Certificate

This is a verifier-facing index to `proof.md`, `root.md`, `hidden.md`, and `rates.md`. It changes no algorithm or bound. Printed parameters are exact decimals. An interval $[a,b]$ below contains the corresponding 150-digit outward-rounded value; an integer floor/ceiling is in the stated units. No numerical row replaces a symbolic proof: each row merely makes the stated finite checks directly auditable.

## 0. Executive delta and audit roadmap

The candidate keeps **the same single uniform protocol** for all six claims. Claim `T` is proved by the root/hidden lists (proof §§3–8), `S` and `P` by proof §9 storage/setup billing, `C` and `U` by the same list lengths plus communication/server billing, and `L` by the client billing. Privacy and correctness are respectively proof §9 with root §4.6/hidden §3.4, and proof §§5–7 with root §4.4. All six manifest claims point here.

| Item | direct base `0a8c21dd` | this candidate | exact consequence |
|---|---:|---:|---|
| public $\alpha$ | $0.773667072216$ | $3868335181/5000000000=0.7736670362$ | improvement $3.6016\cdot10^{-8}$ |
| internal $A_*$ | $0.773667072215$ | $0.773667036$ | $\alpha-A_*=2\cdot10^{-10}>0$ |
| Stage-2 deferral $a_2$ | $.075$ | $.075$ | unchanged |
| optimization | single hidden-column binding | joint knots, control prices, multipliers and public intercepts | all six bounds synchronized |
| $(C_0,C_1)$ | $(.08685829,.08556229)$ | $(.08685429,.08555829)$ | each drops another $400\cdot10^{-8}$ |
| $(C_2,C_3)$ | $(.087463,.086087)$ | unchanged | root price tensors unchanged |
| minimum hidden margin | $10\cdot10^{-8}$ | $3344\cdot10^{-8}$ | more than $334$ times the direct-base floor |
| maximum opposite root sum | $195983626106$ | $195983487118$ | units $10^{-11}$ |
| $\psi_0$ | $0.97991813054$ | $0.97991743560136$ | strict certified ceiling |
| equation (15) lower end | $6.508593756777861075\cdot10^{-13}$ | $7.676734647315135180\cdot10^{-10}$ | $>50/K=5\cdot10^{-19}$ |

The seven width knots remain $D=0,.068,.09,.11,.13554,.15756,.19$. The jointly optimized values are $\kappa=(0,.4275,.4734,.516014,.552656,.57947388,.6165)$, $\rho=(0,0,0,.1552,.318,.443,.39)$, $\omega_4=(0,0,0,0,0,.28307,.31102)$, and $\kappa_C=(0,.4275,.3608,.298186,.236004,.18706017,.1176)$. Trials use $\lambda=(.8687613,.49,.4444503,.3661762,.347315,.32329064,0,.1058,0)$, $(\beta_2,\beta_3)=(.181798,.074877)$ in trials 0–5 and $(.208,.075506)$ in trial 6.

**Fast route.** Check §1 capacities; §2 densities/prices/discount; §3 ledger and the two low-margin expanded groups; §4 all 96 root cells plus curvature; §5 equation (15). The 55-row ledger is an index, not an instruction to recompute 717 columns: `column-ledger-a.md` and `column-ledger-b.md` print **every** column's upper $L$, four lower $C_u$ values, and four full-precision margin floors. The complete review is self-contained in these submission files; no verifier script is assumed available to the mathematical reviewer.

## 1. Fixed-spare routing: exact capacities

In the mixed layout ($i=1,D\ge.09$), put $m_3=\lfloor.124\ell\rfloor$, $B_o=\ell-d-m_3$, $B_4=\lfloor\rho\ell\rfloor$, $B_2=B_o-B_4$, $F_s=d+k+r_2$, and $F_{s,4}=\lfloor\omega_4(D)\ell\rfloor$. The deferred-then-spare list is split after $F_{s,2}=F_s-F_{s,4}$ entries. The cut in the fixed spare bin is at $d+k-F_{s,4}$. Thus the pair and quartet singleton completions have **exact integer sizes**
$$P_2=2B_2-F_{s,2},\qquad P_4=4B_4-F_{s,4}.$$
The source is chosen first and these two windows next, disjointly. Since $0\le r_2\le.075\ell+O(1)$, table column `pair slack` is a limiting lower bound for $P_2/\ell$ after subtracting $r_2/\ell$; column `P4 rate` is the limiting value of $P_4/\ell$. All are nonnegative at every mixed knot, with positive slack wherever needed to absorb bounded rounding. For the earlier knots the mixed layout is disabled; the negative $D=0$ spare-margin entry is irrelevant because $F_{s,4}=0$ there.

| $D$ | $b_2=.876-D-\rho$ | $b_4=\rho$ | pair slack $2b_2-(D+\kappa+.075-\omega_4)$ | P4 rate $4b_4-\omega_4$ | spare margin $\kappa-.02-\omega_4$ | control margin $.9242-D-\kappa-\kappa_C$ | source+groups $.124+2b_2+4b_4$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00000 | 0.876000 | 0.000000 | 1.677000 | 0.000000 | -0.020000 | 0.924200 | 1.876000 |
| 0.06800 | 0.808000 | 0.000000 | 1.045500 | 0.000000 | 0.407500 | 0.001200 | 1.740000 |
| 0.09000 | 0.786000 | 0.000000 | 0.933600 | 0.000000 | 0.453400 | 0.000000 | 1.696000 |
| 0.11000 | 0.610800 | 0.155200 | 0.520586 | 0.620800 | 0.496014 | 0.000000 | 1.966400 |
| 0.13554 | 0.422460 | 0.318000 | 0.081724 | 1.272000 | 0.532656 | 0.000000 | 2.240920 |
| 0.15756 | 0.275440 | 0.443000 | 0.021916 | 1.488930 | 0.276403 | 0.000105 | 2.446880 |
| 0.19000 | 0.296000 | 0.390000 | 0.021520 | 1.248980 | 0.285480 | 0.000100 | 2.276000 |

At every knot, pair slack exceeds $.018$, quartet completion is nonnegative, the quartet-spare segment ends at least $.02\ell$ before the spare bin ends, and control margin is nonnegative. Because each expression is affine between knots, the strict interior slack survives. Exact floors change these rates by only $O(1/\ell)$. In particular $.9242<.925$ supplies an additional $.0008\ell$ guard beyond the tabulated margin, proving $m=\ell-d-k\ge k_C+.075\ell$ after rounding. Also source+groups is below $2.45<3$, while hidden §3.2 proves $n_s\ge3\ell$ eventually in A; therefore all three singleton windows fit. The condition $0\le F_{s,4}\le d+k$ follows from $\omega_4<\kappa$.

**Independent affine controls; no omitted switch.** The schedule $\kappa_C$ is defined directly by interpolation in hidden §3.2, rather than by $\min(\kappa,.9242-D-\kappa)$. In knot order, the exact control slacks $\kappa-\kappa_C$ are $(0,0,.1126,.217828,.316652,.39241371,.4989)$ and the capacity margins $.9242-D-\kappa-\kappa_C$ are $(.9242,.0012,0,0,0,0,.0001)$, all nonnegative. On any knot interval write $D=(1-t)D_q+tD_{q+1}$. Independent interpolation gives $r(D)=(1-t)r(D_q)+tr(D_{q+1})$ for $r=\kappa,\rho,\omega_4,\kappa_C$, so both control inequalities are the same convex combination of their two endpoint inequalities and hold everywhere on that interval. Explicitly, on all of $[.068,.09]$,
$$\kappa_C=.4275-\frac{667}{220}(D-.068),\qquad\kappa-\kappa_C=\frac{563}{110}(D-.068)\ge0,$$
$$.9242-D-\kappa-\kappa_C=.0012-\frac3{55}(D-.068)\ge0.$$
There is no interior minimum-branch switch. The expressions for $\omega$ and $C/\ell$ switch only at the listed knot $.068$ (where $.438=219D/34$), and the mixed-layout decision switches only at the listed knot $.09$. With branch indices and $u_2$ fixed, $F_s,F_{s,2},F_{s,4},b_2,b_4,n,\kappa-\kappa_C,s,\omega_i$ are therefore affine on every corner block. Consequently `rates.md` §3.7's endpoint reduction uses the actual affine schedule, with identical knot values, prices, and certified margins and no missing interior corner.

## 2. Separate densities, price floors, and one discount

Let $J_2' ,J_4' $ be incoming flag counts on the two fixed preferred segments and $x$ the surviving-singleton density. With $e=\ell/h$, $b_2=.876-D-\rho$, $b_4=\rho$, and $\omega_i=D+\kappa+u_2-\omega_4$, the two **distinct** densities satisfy, up to the already charged mesh,
$$2eb_2z=J_2'+e(2b_2-\omega_i)x,\qquad4eb_4z_4=J_4'+e(4b_4-\omega_4)x.$$
The first denominator counts two sites per pair, the second four per quartet. Neither $z=x$ nor $z_4=z$ is assumed. Pair excess uses $z$ and quartet excess uses $z_4$.

For the four first-type branches, $(p_2,p_4)$ is respectively $(0,0),(1,1),(1,0),(0,1)$ at $j=0,1,3,4$; $Q_j=.1454+.027p_2$, $R_j=R_*+.017p_4$, with $R_*=.0712$ at $m=0$ and $.0762$ otherwise. The exceptional second-type branch $j=2$ uses $Q_2=.528,R_2=1.055$. Thus
$$P_A=\Phi_l(F+Q_j/2),\qquad P_M=\Phi_l(F+R_j/4),\qquad P_F=\Phi_l(F),$$
and $H_j=\Delta(.124-u_3)+(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j$. The following are outward $10^{-10}$ intervals of $P_A$ and $P_M$ for every price key and every mixed branch.

| key | $j$ | $F$ | $P_A$ | $P_M$ | premium $P_A-P_M$ |
|---|---|---:|---:|---:|---:|
| 000 | 0 | 0.3219280948 | [0.2107652823,0.2107652824] | [0.1798409909,0.1798409910] | [0.0309242913,0.0309242914] |
| 000 | 1 | 0.3219280948 | [0.2184482431,0.2184482432] | [0.1822165836,0.1822165837] | [0.0362316594,0.0362316595] |
| 000 | 2 | 0.3219280948 | [0.3225075289,0.3225075290] | [0.3223574939,0.3223574940] | [0.0001500349,0.0001500350] |
| 000 | 3 | 0.3219280948 | [0.2184482431,0.2184482432] | [0.1798409909,0.1798409910] | [0.0386072521,0.0386072522] |
| 000 | 4 | 0.3219280948 | [0.2107652823,0.2107652824] | [0.1822165836,0.1822165837] | [0.0285486986,0.0285486987] |
| 001 | 0 | [0.3199016947,0.3199016948] | [0.2096147160,0.2096147161] | [0.1794073454,0.1794073455] | [0.0302073705,0.0302073706] |
| 001 | 1 | [0.3199016947,0.3199016948] | [0.2172930264,0.2172930265] | [0.1817823743,0.1817823744] | [0.0355106521,0.0355106522] |
| 001 | 2 | [0.3199016947,0.3199016948] | [0.3212917049,0.3212917050] | [0.3211417542,0.3211417543] | [0.0001499506,0.0001499507] |
| 001 | 3 | [0.3199016947,0.3199016948] | [0.2172930264,0.2172930265] | [0.1794073454,0.1794073455] | [0.0378856810,0.0378856811] |
| 001 | 4 | [0.3199016947,0.3199016948] | [0.2096147160,0.2096147161] | [0.1817823743,0.1817823744] | [0.0278323417,0.0278323418] |
| 010 | 0 | 0.3219280948 | [0.2087060788,0.2087060789] | [0.1783117380,0.1783117381] | [0.0303943408,0.0303943409] |
| 010 | 1 | 0.3219280948 | [0.2162469574,0.2162469575] | [0.1806490620,0.1806490621] | [0.0355978954,0.0355978955] |
| 010 | 2 | 0.3219280948 | [0.3180110203,0.3180110204] | [0.3178647550,0.3178647551] | [0.0001462652,0.0001462653] |
| 010 | 3 | 0.3219280948 | [0.2162469574,0.2162469575] | [0.1783117380,0.1783117381] | [0.0379352194,0.0379352195] |
| 010 | 4 | 0.3219280948 | [0.2087060788,0.2087060789] | [0.1806490620,0.1806490621] | [0.0280570168,0.0280570169] |
| 011 | 0 | [0.3199016947,0.3199016948] | [0.2075764404,0.2075764405] | [0.1778850334,0.1778850335] | [0.0296914070,0.0296914071] |
| 011 | 1 | [0.3199016947,0.3199016948] | [0.2151133625,0.2151133626] | [0.1802218783,0.1802218784] | [0.0348914842,0.0348914843] |
| 011 | 2 | [0.3199016947,0.3199016948] | [0.3168257088,0.3168257089] | [0.3166795157,0.3166795158] | [0.0001461931,0.0001461932] |
| 011 | 3 | [0.3199016947,0.3199016948] | [0.2151133625,0.2151133626] | [0.1778850334,0.1778850335] | [0.0372283291,0.0372283292] |
| 011 | 4 | [0.3199016947,0.3199016948] | [0.2075764404,0.2075764405] | [0.1802218783,0.1802218784] | [0.0273545621,0.0273545622] |
| 100 | 0 | 0.3219280948 | [0.2107652823,0.2107652824] | [0.1798409909,0.1798409910] | [0.0309242913,0.0309242914] |
| 100 | 1 | 0.3219280948 | [0.2184482431,0.2184482432] | [0.1822165836,0.1822165837] | [0.0362316594,0.0362316595] |
| 100 | 2 | 0.3219280948 | [0.3225075289,0.3225075290] | [0.3223574939,0.3223574940] | [0.0001500349,0.0001500350] |
| 100 | 3 | 0.3219280948 | [0.2184482431,0.2184482432] | [0.1798409909,0.1798409910] | [0.0386072521,0.0386072522] |
| 100 | 4 | 0.3219280948 | [0.2107652823,0.2107652824] | [0.1822165836,0.1822165837] | [0.0285486986,0.0285486987] |
| 101 | 0 | [0.3198858457,0.3198858458] | [0.2096057199,0.2096057200] | [0.1793984943,0.1793984944] | [0.0302072255,0.0302072256] |
| 101 | 1 | [0.3198858457,0.3198858458] | [0.2172839939,0.2172839940] | [0.1817735116,0.1817735117] | [0.0355104823,0.0355104824] |
| 101 | 2 | [0.3198858457,0.3198858458] | [0.3212821983,0.3212821984] | [0.3211322483,0.3211322484] | [0.0001499500,0.0001499501] |
| 101 | 3 | [0.3198858457,0.3198858458] | [0.2172839939,0.2172839940] | [0.1793984943,0.1793984944] | [0.0378854996,0.0378854997] |
| 101 | 4 | [0.3198858457,0.3198858458] | [0.2096057199,0.2096057200] | [0.1817735116,0.1817735117] | [0.0278322082,0.0278322083] |
| 110 | 0 | 0.3219280948 | [0.2084600436,0.2084600437] | [0.1781290888,0.1781290889] | [0.0303309547,0.0303309548] |
| 110 | 1 | 0.3219280948 | [0.2159839201,0.2159839202] | [0.1804618371,0.1804618372] | [0.0355220829,0.0355220830] |
| 110 | 2 | 0.3219280948 | [0.3174728619,0.3174728620] | [0.3173270492,0.3173270493] | [0.0001458126,0.0001458127] |
| 110 | 3 | 0.3219280948 | [0.2159839201,0.2159839202] | [0.1781290888,0.1781290889] | [0.0378548312,0.0378548313] |
| 110 | 4 | 0.3219280948 | [0.2084600436,0.2084600437] | [0.1804618371,0.1804618372] | [0.0279982064,0.0279982065] |
| 111 | 0 | [0.3198858457,0.3198858458] | [0.2073240959,0.2073240960] | [0.1776945214,0.1776945215] | [0.0296295745,0.0296295746] |
| 111 | 1 | [0.3198858457,0.3198858458] | [0.2148440692,0.2148440693] | [0.1800267913,0.1800267914] | [0.0348172778,0.0348172779] |
| 111 | 2 | [0.3198858457,0.3198858458] | [0.3162819739,0.3162819740] | [0.3161362325,0.3161362326] | [0.0001457414,0.0001457415] |
| 111 | 3 | [0.3198858457,0.3198858458] | [0.2148440692,0.2148440693] | [0.1776945214,0.1776945215] | [0.0371495478,0.0371495479] |
| 111 | 4 | [0.3198858457,0.3198858458] | [0.2073240959,0.2073240960] | [0.1800267913,0.1800267914] | [0.0272973045,0.0272973046] |

For $j=2$, $.264=Q_2/2>R_2/4=.26375$, so monotonicity of $\Phi_l$ gives $P_A\ge P_M$ even at $l=0$. On other branches $Q_j/2>R_j/4>0$. Together with $F+Q_j/2\le1$ these give the needed $C_2\ge P_A\ge P_M\ge P_F$. The ordinary-pair floors in `rates.md` give $q_o+.30q_o'<.1454$, $q_o'<.027$, and $U_3+c-2F<.528$. The ordinary-quartet rows give derivative $<.017$, records $.0712/.0762$, and $U_3+3c-4F<1.055$.

Before aggregation the two density identities give exactly $Q_jJ_2'/2+R_jJ_4'/4+e[(b_2-\omega_i/2)Q_j+(b_4-\omega_4/4)R_j]x$. Since $Q_j/2\ge R_j/4$ and $J'=J_2'+J_4'$, the preferred part is at most $Q_jJ'/2$; adding the source charge yields $H_jx$. This is the whole mixed-list aggregation step.

**Exactly one retained inherited-axis discount.** Equation (21) supplies a possible exceptional discount at Stage 2. A second such factor is available at mixed Stage 3 because there is a **new joint tag** and one joint type covering both group sizes: its uniform term uses averages and its exceptional term uses maxima for both sizes. When assembling (25), we conservatively retain only one of these two available discounts and drop the other by weakening $S(h)2^{-d}$ to $S(h)$. The displayed single $-iD$ is the only retained discount. There is no $2^{-2d}$, no per-pool factor, and no Stage-3 release of additional axes.

## 3. Hidden split: complete aggregate ledger and tight traces

For each column, `rates.md` (26) computes $L$ and $C_u$; the certified margin is $C_u-L$. The two column ledgers expand all 717 records, including every nonbinding record. The 55 aggregate rows below are exactly those in `rates.md`: each entry is the floor in $10^{-8}$ units over all that row's columns for one symbol. `columns` is a reproducibility count, not an extra assumption. The rows sum to $26\cdot18+27\cdot9+4+2=717$ columns and $2868$ comparisons.

| group | columns | u0 | u1 | u2 | u3 | row floor |
|---|---:|---:|---:|---:|---:|---:|
| 0L0 | 18 | 1304484 | 4386234 | 916459 | 38313 | 38313 |
| 0L1 | 18 | 1150568 | 4396560 | 684207 | 53431 | 53431 |
| 0R0 | 18 | 852880 | 4780918 | 126125 | 62880 | 62880 |
| 0R1 | 18 | 929996 | 4801379 | 223108 | 146436 | 146436 |
| 1L0 | 18 | 509473 | 1493710 | 316108 | 108848 | 108848 |
| 1L1 | 18 | 543407 | 1488327 | 398472 | 119057 | 119057 |
| 1R0 | 18 | 404241 | 1599183 | 117618 | 21338 | 21338 |
| 1R1 | 18 | 454532 | 1606725 | 212979 | 66270 | 66270 |
| 2L0 | 18 | 254190 | 986556 | 46000 | 18643 | 18643 |
| 2L1 | 18 | 289522 | 965960 | 100163 | 100979 | 100163 |
| 2L2 | 9 | 1989644 | 1709735 | 2360295 | 772836 | 772836 |
| 2L3 | 9 | 1176402 | 1646338 | 1190919 | 100979 | 100979 |
| 2L4 | 9 | 1059776 | 1721680 | 998414 | 670924 | 670924 |
| 2R0 | 18 | 235883 | 1167224 | 4780 | 11551 | 4780 |
| 2R1 | 18 | 338364 | 1139063 | 99930 | 72899 | 72899 |
| 2R2 | 9 | 750717 | 934781 | 884827 | 764520 | 750717 |
| 2R3 | 9 | 336298 | 1265611 | 97852 | 79114 | 79114 |
| 2R4 | 9 | 237972 | 1193824 | 6881 | 21031 | 6881 |
| 3L0 | 18 | 149858 | 121697 | 19860 | 35697 | 19860 |
| 3L1 | 18 | 169647 | 15436 | 27986 | 295279 | 15436 |
| 3L2 | 9 | 367699 | 49861 | 543764 | 3649426 | 49861 |
| 3L3 | 9 | 167788 | 268148 | 26112 | 941282 | 26112 |
| 3L4 | 9 | 151745 | 123561 | 19252 | 61894 | 19252 |
| 3R0 | 18 | 186745 | 203810 | 8533 | 13959 | 8533 |
| 3R1 | 18 | 284636 | 155059 | 93553 | 68172 | 68172 |
| 3R2 | 9 | 500454 | 52281 | 715218 | 2491019 | 52281 |
| 3R3 | 9 | 280863 | 426188 | 89625 | 166090 | 89625 |
| 3R4 | 9 | 190512 | 337912 | 20259 | 33437 | 20259 |
| 4L0 | 18 | 210978 | 8546 | 10609 | 54324 | 8546 |
| 4L1 | 18 | 266303 | 35068 | 27260 | 72508 | 27260 |
| 4L2 | 9 | 396856 | 146211 | 444162 | 4170286 | 146211 |
| 4L3 | 9 | 262641 | 207265 | 23442 | 68766 | 23442 |
| 4L4 | 9 | 225390 | 160245 | 14734 | 51308 | 14734 |
| 4R0 | 18 | 210611 | 84788 | 3393 | 71801 | 3393 |
| 4R1 | 18 | 329079 | 77503 | 81228 | 104637 | 77503 |
| 4R2 | 9 | 978448 | 566698 | 1098470 | 3677024 | 566698 |
| 4R3 | 9 | 405431 | 612338 | 57250 | 430890 | 57250 |
| 4R4 | 9 | 366993 | 580980 | 23964 | 273661 | 23964 |
| 5L0 | 18 | 213088 | 10114 | 3344 | 963271 | 3344 |
| 5L1 | 18 | 294383 | 26992 | 52471 | 1829995 | 26992 |
| 5L2 | 9 | 867825 | 645832 | 871128 | 5700791 | 645832 |
| 5L3 | 9 | 420519 | 481986 | 28803 | 1829058 | 28803 |
| 5L4 | 9 | 424876 | 378750 | 72084 | 964945 | 72084 |
| 5R0 | 18 | 261370 | 16495 | 10439 | 3395 | 3395 |
| 5R1 | 18 | 379726 | 130097 | 85111 | 374597 | 85111 |
| 5R2 | 9 | 5701219 | 5131060 | 5791522 | 8713441 | 5131060 |
| 5R3 | 9 | 568078 | 704192 | 63359 | 374598 | 63359 |
| 5R4 | 9 | 540392 | 669897 | 31113 | 18988 | 18988 |
| 6C0 | 18 | 10225 | 71124 | 10225 | 40182 | 10225 |
| 6C1 | 18 | 21978 | 23612 | 21978 | 399704 | 21978 |
| 6C2 | 9 | 4201129 | 3686825 | 4201129 | 4880153 | 3686825 |
| 6C3 | 9 | 27067 | 581679 | 27067 | 24054 | 24054 |
| 6C4 | 9 | 34556 | 406904 | 34556 | 305663 | 34556 |
| 7 | 4 | 88124313 | 95999248 | 88124313 | 134243214 | 88124313 |
| 8C | 2 | 93361210 | 103832176 | 93361210 | 144601807 | 93361210 |

The smallest row floors are those of `5L0` and `4R0`, all above $3000\cdot10^{-8}$. Their binding columns are expanded below. Every displayed scalar is an outward interval at $10^{-10}$; `margin floor` is in $10^{-8}$ units. Coordinates are $(D,l,m,u_2,u_3,i,j,\text{position})$ with $e=.0751$, $N=1-3e$, and $j=0$. These rows supply all inputs to (26): $N\Phi_\lambda(A_0)$, $P_F,v_{01},v_{02}$, then $T_0,T_1,t_u,Z_u$, and finally $C_u=-(b_*+Z_u)/2$. The integer $B_*,\Gamma$ for each key is in `rates.md`; $b_*=10^{-7}B_*-10^{-8}\mathrm{shift}$ and $\gamma=10^{-7}\Gamma$.

### Group 5L0

**u0; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0,u_3=0.124,i=0,j=0,0$; $B_*=-25288641,\Gamma=711398$.

- $A_0=[0.1774628032,0.1774628033]$; $N\Phi_\lambda(A_0)=[0.0703370963,0.0703370964]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036721134,0.0036721135]$, $v_{01}=[0.4631415587,0.4631415588]$, $v_{02}=[0.2560081371,0.2560081372]$; then $T_0=[1.6971972902,1.6971972903],T_1=[1.4974603589,1.4974603590]$ and $t_u=[0.5496552371,0.5496552372]$.
- $b_*=-2.5506883700$, $Z_u=[-1.1649650077,-1.1649650076]$, hence $C_u=[1.8578266888,1.8578266889]$; $L=[1.8556958037,1.8556958038]$.
- Therefore $C_u-L=[0.0021308851,0.0021308852]$, and **margin floor = 213088**; the published row value is 213088.

**u1; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25370602,\Gamma=187632$.

- $A_0=[0.1771740821,0.1771740822]$; $N\Phi_\lambda(A_0)=[0.0702200703,0.0702200704]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036718485,0.0036718486]$, $v_{01}=[0.4262823136,0.4262823137]$, $v_{02}=[0.2383124959,0.2383124960]$; then $T_0=[1.6827686264,1.6827686265],T_1=[1.5001214817,1.5001214818]$ and $t_u=[0.6796308384,0.6796308385]$.
- $b_*=-2.5588844700$, $Z_u=[-1.1768625815,-1.1768625814]$, hence $C_u=[1.8678735257,1.8678735258]$; $L=[1.8677723841,1.8677723842]$.
- Therefore $C_u-L=[0.0001011415,0.0001011416]$, and **margin floor = 10114**; the published row value is 10114.

**u2; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25370602,\Gamma=187632$.

- $A_0=[0.1771740821,0.1771740822]$; $N\Phi_\lambda(A_0)=[0.0702200703,0.0702200704]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036718485,0.0036718486]$, $v_{01}=[0.4262823136,0.4262823137]$, $v_{02}=[0.2383124959,0.2383124960]$; then $T_0=[1.6701572744,1.6701572745],T_1=[1.4959975373,1.4959975374]$ and $t_u=[0.4906780455,0.4906780456]$.
- $b_*=-2.5588844700$, $Z_u=[-1.1767271841,-1.1767271840]$, hence $C_u=[1.8678058270,1.8678058271]$; $L=[1.8677723841,1.8677723842]$.
- Therefore $C_u-L=[0.0000334428,0.0000334429]$, and **margin floor = 3344**; the published row value is 3344.

**u3; coordinates** $D=0.15756,l=0,m=0,u_2=0.075,u_3=0.124,i=1,j=0,0$; $B_*=-25380745,\Gamma=541183$.

- $A_0=[0.2097757991,0.2097757992]$; $N\Phi_\lambda(A_0)=[0.0834876898,0.0834876899]$; $P_F=[0.1699250014,0.1699250015]$.
- $c_*=[0.0327449047,0.0327449048]$, $v_{01}=[0.4169278903,0.4169278904]$, $v_{02}=[0.1932578039,0.1932578040]$; then $T_0=[1.6485581284,1.6485581285],T_1=[1.5033602124,1.5033602125]$ and $t_u=[0.8865922904,0.8865922905]$.
- $b_*=-2.5480845000$, $Z_u=[-1.1986363785,-1.1986363784]$, hence $C_u=[1.8733604392,1.8733604393]$; $L=[1.8637277270,1.8637277271]$.
- Therefore $C_u-L=[0.0096327121,0.0096327122]$, and **margin floor = 963271**; the published row value is 963271.

### Group 4R0

**u0; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25207802,\Gamma=73825$.

- $A_0=[0.1771740821,0.1771740822]$; $N\Phi_\lambda(A_0)=[0.0701917082,0.0701917083]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036689189,0.0036689190]$, $v_{01}=[0.4262764543,0.4262764544]$, $v_{02}=[0.2383124959,0.2383124960]$; then $T_0=[1.6945219634,1.6945219635],T_1=[1.5196821873,1.5196821874]$ and $t_u=[0.5550681535,0.5550681536]$.
- $b_*=-2.5426044700$, $Z_u=[-1.1318946979,-1.1318946978]$, hence $C_u=[1.8372495839,1.8372495840]$; $L=[1.8351434650,1.8351434651]$.
- Therefore $C_u-L=[0.0021061188,0.0021061189]$, and **margin floor = 210611**; the published row value is 210611.

**u1; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0,u_3=0.124,i=0,j=0,0$; $B_*=-25149137,\Gamma=607121$.

- $A_0=[0.1774628032,0.1774628033]$; $N\Phi_\lambda(A_0)=[0.0703086419,0.0703086420]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036691791,0.0036691792]$, $v_{01}=[0.4631356901,0.4631356902]$, $v_{02}=[0.2560081371,0.2560081372]$; then $T_0=[1.7346343133,1.7346343134],T_1=[1.5260254208,1.5260254209]$ and $t_u=[0.6814032156,0.6814032157]$.
- $b_*=-2.5367379700$, $Z_u=[-1.1110891026,-1.1110891025]$, hence $C_u=[1.8239135362,1.8239135363]$; $L=[1.8230656540,1.8230656541]$.
- Therefore $C_u-L=[0.0008478821,0.0008478822]$, and **margin floor = 84788**; the published row value is 84788.

**u2; coordinates** $D=0.15756,l=0,m=0.074877,u_2=0.075,u_3=0,i=1,j=0,0$; $B_*=-25236378,\Gamma=-413332$.

- $A_0=[0.2104267785,0.2104267786]$; $N\Phi_\lambda(A_0)=[0.0837137179,0.0837137180]$; $P_F=[0.1687995750,0.1687995751]$.
- $c_*=[0.0325857914,0.0325857915]$, $v_{01}=[0.4158916324,0.4158916325]$, $v_{02}=[0.1925131152,0.1925131153]$; then $T_0=[1.6673127858,1.6673127859],T_1=[1.5189910236,1.5189910237]$ and $t_u=[0.4939441096,0.4939441097]$.
- $b_*=-2.5433157300$, $Z_u=[-1.1412989050,-1.1412989049]$, hence $C_u=[1.8423073174,1.8423073175]$; $L=[1.8422733777,1.8422733778]$.
- Therefore $C_u-L=[0.0000339397,0.0000339398]$, and **margin floor = 3393**; the published row value is 3393.

**u3; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25207802,\Gamma=73825$.

- $A_0=[0.1771740821,0.1771740822]$; $N\Phi_\lambda(A_0)=[0.0701917082,0.0701917083]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036689189,0.0036689190]$, $v_{01}=[0.4262764543,0.4262764544]$, $v_{02}=[0.2383124959,0.2383124960]$; then $T_0=[1.7072541868,1.7072541869],T_1=[1.5234874315,1.5234874316]$ and $t_u=[0.8883349400,0.8883349401]$.
- $b_*=-2.5426044700$, $Z_u=[-1.1291184862,-1.1291184861]$, hence $C_u=[1.8358614780,1.8358614781]$; $L=[1.8351434650,1.8351434651]$.
- Therefore $C_u-L=[0.0007180130,0.0007180131]$, and **margin floor = 71801**; the published row value is 71801.

The lower end of every one of the 2868 certified margins exceeds $2^{-35}+10^{-10}$. The minimum floors at $3344\cdot10^{-8}$ at `5L0/u2`; its full outward lower endpoint is printed below, so there is no rounding borderline requiring the reviewer to infer extra digits.

## 4. Root unit cells and curvature

Each root trial has 24 cells: $j=0,1,2,3$; type `a` is $(n_j,h_j,s_j)=(1,0,0)$ with bits $(0,U_j)$, type `b` is $(1,1,0)$ with bits $(1,V_j)$, type `c` is $(1,1,1)$ with bits $(1,1-V_j)$; and $X=0,1$. For every cell the following gives the complete interval for $\lfloor10^{11}\mathcal L\rfloor$ and $\lceil10^{11}\mathcal L\rceil$ in `lo,hi`, plus its group ceiling $q$ from `proof.md`. `ab` names the two marginal bits used to select $q$. Hence all 96 cells are directly checked against $q-25\le10^{11}\mathcal L\le q$; no cell reconstruction is needed.

### Root trial 0

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91257518988 | 91257518989 | 91257518992 |
| j0a X1 | 00 | 91257518988 | 91257518989 | 91257518992 |
| j0b X0 | 10 | 109992411995 | 109992411996 | 109992411996 |
| j0b X1 | 10 | 109992411995 | 109992411996 | 109992411996 |
| j0c X0 | 11 | 104725968120 | 104725968121 | 104725968122 |
| j0c X1 | 11 | 104725968120 | 104725968121 | 104725968122 |
| j1a X0 | 01 | 85991075113 | 85991075114 | 85991075114 |
| j1a X1 | 01 | 85991075112 | 85991075113 | 85991075114 |
| j1b X0 | 11 | 104725968120 | 104725968121 | 104725968122 |
| j1b X1 | 11 | 104725968120 | 104725968121 | 104725968122 |
| j1c X0 | 10 | 109992411991 | 109992411992 | 109992411996 |
| j1c X1 | 10 | 109992411991 | 109992411992 | 109992411996 |
| j2a X0 | 00 | 91257518991 | 91257518992 | 91257518992 |
| j2a X1 | 00 | 91257518991 | 91257518992 | 91257518992 |
| j2b X0 | 11 | 104725968119 | 104725968120 | 104725968122 |
| j2b X1 | 11 | 104725968119 | 104725968120 | 104725968122 |
| j2c X0 | 10 | 109992411990 | 109992411991 | 109992411996 |
| j2c X1 | 10 | 109992411990 | 109992411991 | 109992411996 |
| j3a X0 | 01 | 85991075109 | 85991075110 | 85991075114 |
| j3a X1 | 01 | 85991075109 | 85991075110 | 85991075114 |
| j3b X0 | 10 | 109992411995 | 109992411996 | 109992411996 |
| j3b X1 | 10 | 109992411995 | 109992411996 | 109992411996 |
| j3c X0 | 11 | 104725968121 | 104725968122 | 104725968122 |
| j3c X1 | 11 | 104725968121 | 104725968122 | 104725968122 |

### Root trial 1

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91250240676 | 91250240677 | 91250240681 |
| j0a X1 | 00 | 91250240676 | 91250240677 | 91250240681 |
| j0b X0 | 10 | 110024495012 | 110024495013 | 110024495017 |
| j0b X1 | 10 | 110024495012 | 110024495013 | 110024495017 |
| j0c X0 | 11 | 104733246428 | 104733246429 | 104733246437 |
| j0c X1 | 11 | 104733246428 | 104733246429 | 104733246437 |
| j1a X0 | 01 | 85958992100 | 85958992101 | 85958992101 |
| j1a X1 | 01 | 85958992100 | 85958992101 | 85958992101 |
| j1b X0 | 11 | 104733246436 | 104733246437 | 104733246437 |
| j1b X1 | 11 | 104733246436 | 104733246437 | 104733246437 |
| j1c X0 | 10 | 110024495012 | 110024495013 | 110024495017 |
| j1c X1 | 10 | 110024495012 | 110024495013 | 110024495017 |
| j2a X0 | 00 | 91250240680 | 91250240681 | 91250240681 |
| j2a X1 | 00 | 91250240680 | 91250240681 | 91250240681 |
| j2b X0 | 11 | 104733246429 | 104733246430 | 104733246437 |
| j2b X1 | 11 | 104733246429 | 104733246430 | 104733246437 |
| j2c X0 | 10 | 110024495007 | 110024495008 | 110024495017 |
| j2c X1 | 10 | 110024495007 | 110024495008 | 110024495017 |
| j3a X0 | 01 | 85958992095 | 85958992096 | 85958992101 |
| j3a X1 | 01 | 85958992095 | 85958992096 | 85958992101 |
| j3b X0 | 10 | 110024495016 | 110024495017 | 110024495017 |
| j3b X1 | 10 | 110024495016 | 110024495017 | 110024495017 |
| j3c X0 | 11 | 104733246432 | 104733246433 | 104733246437 |
| j3c X1 | 11 | 104733246432 | 104733246433 | 104733246437 |

### Root trial 2

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91035146612 | 91035146613 | 91035146613 |
| j0a X1 | 00 | 91035146612 | 91035146613 | 91035146613 |
| j0b X0 | 10 | 109974673508 | 109974673509 | 109974673516 |
| j0b X1 | 10 | 109974673507 | 109974673508 | 109974673516 |
| j0c X0 | 11 | 104942868885 | 104942868886 | 104942868894 |
| j0c X1 | 11 | 104942868884 | 104942868885 | 104942868894 |
| j1a X0 | 01 | 86003341994 | 86003341995 | 86003341999 |
| j1a X1 | 01 | 86003341994 | 86003341995 | 86003341999 |
| j1b X0 | 11 | 104942868887 | 104942868888 | 104942868894 |
| j1b X1 | 11 | 104942868886 | 104942868887 | 104942868894 |
| j1c X0 | 10 | 109974673513 | 109974673514 | 109974673516 |
| j1c X1 | 10 | 109974673512 | 109974673513 | 109974673516 |
| j2a X0 | 00 | 91035146609 | 91035146610 | 91035146613 |
| j2a X1 | 00 | 91035146609 | 91035146610 | 91035146613 |
| j2b X0 | 11 | 104942868893 | 104942868894 | 104942868894 |
| j2b X1 | 11 | 104942868893 | 104942868894 | 104942868894 |
| j2c X0 | 10 | 109974673515 | 109974673516 | 109974673516 |
| j2c X1 | 10 | 109974673514 | 109974673515 | 109974673516 |
| j3a X0 | 01 | 86003341998 | 86003341999 | 86003341999 |
| j3a X1 | 01 | 86003341997 | 86003341998 | 86003341999 |
| j3b X0 | 10 | 109974673507 | 109974673508 | 109974673516 |
| j3b X1 | 10 | 109974673507 | 109974673508 | 109974673516 |
| j3c X0 | 11 | 104942868881 | 104942868882 | 104942868894 |
| j3c X1 | 11 | 104942868881 | 104942868882 | 104942868894 |

### Root trial 3

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91023805367 | 91023805368 | 91023805368 |
| j0a X1 | 00 | 91023805367 | 91023805368 | 91023805368 |
| j0b X0 | 10 | 110014636631 | 110014636632 | 110014636632 |
| j0b X1 | 10 | 110014636631 | 110014636632 | 110014636632 |
| j0c X0 | 11 | 104954221687 | 104954221688 | 104954221689 |
| j0c X1 | 11 | 104954221688 | 104954221689 | 104954221689 |
| j1a X0 | 01 | 85963390425 | 85963390426 | 85963390426 |
| j1a X1 | 01 | 85963390425 | 85963390426 | 85963390426 |
| j1b X0 | 11 | 104954221687 | 104954221688 | 104954221689 |
| j1b X1 | 11 | 104954221687 | 104954221688 | 104954221689 |
| j1c X0 | 10 | 110014636628 | 110014636629 | 110014636632 |
| j1c X1 | 10 | 110014636628 | 110014636629 | 110014636632 |
| j2a X0 | 00 | 91023805366 | 91023805367 | 91023805368 |
| j2a X1 | 00 | 91023805367 | 91023805368 | 91023805368 |
| j2b X0 | 11 | 104954221688 | 104954221689 | 104954221689 |
| j2b X1 | 11 | 104954221688 | 104954221689 | 104954221689 |
| j2c X0 | 10 | 110014636626 | 110014636627 | 110014636632 |
| j2c X1 | 10 | 110014636627 | 110014636628 | 110014636632 |
| j3a X0 | 01 | 85963390424 | 85963390425 | 85963390426 |
| j3a X1 | 01 | 85963390424 | 85963390425 | 85963390426 |
| j3b X0 | 10 | 110014636629 | 110014636630 | 110014636632 |
| j3b X1 | 10 | 110014636629 | 110014636630 | 110014636632 |
| j3c X0 | 11 | 104954221687 | 104954221688 | 104954221689 |
| j3c X1 | 11 | 104954221687 | 104954221688 | 104954221689 |

The group ceilings and opposite sums (all units $10^{-11}$) are:

| trial | q00 | q01 | q10 | q11 | q00+q11 | q01+q10 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 91257518992 | 85991075114 | 109992411996 | 104725968122 | 195983487114 | 195983487110 |
| 1 | 91250240681 | 85958992101 | 110024495017 | 104733246437 | 195983487118 | 195983487118 |
| 2 | 91035146613 | 86003341999 | 109974673516 | 104942868894 | 195978015507 | 195978015515 |
| 3 | 91023805368 | 85963390426 | 110014636632 | 104954221689 | 195978027057 | 195978027058 |

Rounding curvature upward to thousandths gives this direct cross-product calculation; `cross` is $\lceil10^5(.120424)^2Z_DZ_E\rceil$ and is below $10^5$, so $(t\ln2)^2Z(A_D)Z(A_E)<1$.

| trial | $Z_D$ | $Z_E$ | cross |
|---|---:|---:|---:|
| 0 | 9.280 | 3.007 | $\lceil0.014501939776\cdot9.280\cdot3.007\cdot10^5\rceil=40468$ |
| 1 | 9.287 | 3.086 | $\lceil0.014501939776\cdot9.287\cdot3.086\cdot10^5\rceil=41563$ |
| 2 | 18.984 | 2.992 | $\lceil0.014501939776\cdot18.984\cdot2.992\cdot10^5\rceil=82372$ |
| 3 | 19.055 | 3.078 | $\lceil0.014501939776\cdot19.055\cdot3.078\cdot10^5\rceil=85056$ |

The full coefficient ceilings $A_D,A_E$ are the four rows immediately above equation (15) in `proof.md`; these 56 coefficients and all eight $Z$ entries are tabulated in the submission, so the curvature check invokes no external checker.

## 5. Exact equation (15), $\psi_0$, and conversion to the declared $\alpha$

The suffix parameters have the $10^{-15}$ floors $M_0:2154578748313062$, $M_1:4558264085275095$, $V:789163583549128$, $B:505403224524207$, $W:747161748571644$, $p:373345038692966$, $Q:687028316533049$. Thus $Q<Q_{\rm up}=.68702831653305$. The maximum opposite sum is $195983487118$, giving $\mathcal J<.97991743560136$; the other prices are $1+t(.087463)-.194G=.97657321039198$ and $.805+t=.97873466$. Therefore $\psi_0=.97991743560136$ is a strict ceiling.

Using $t=.17373466$, $K=10^{20}$, $A_*=.773667036$, and $z_*=1-A_*=.226332964$:

1. $(1+t)A_*=0.908079815452667760000$.
2. $1+t+(\psi_0+100/K)/2=1.663693377800680000500$.
3. $z_*[1+t+(\psi_0+100/K)/2]=0.376548653384799705728$.
4. $A_*Q_{\rm up}=0.531531161300194589539$.
5. Directed subtraction uses the lower end of the first product and **upper** ends of both subtracted products: $0.908079815452667760000-0.376548653384799705729-0.531531161300194589540=0.000000000767673464731>0.0000000000000000005=50/K$. The last digits can therefore be one unit above the displayed product floors.

This is the condition that multiplies $m$ in proof §8. Also $2v(1+t)=6.28428919138491884<50$, $3z_*=.678998892<.68$, and $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$. Hence every correction list, the root list, and all implied $T,C,U,L$ work are $2^{A_*m+o(m)}$. Since $m=\lceil\log n\rceil+1$, any $\alpha>A_*$ converts this to $n^{\alpha+o(1)}$.

Exactly, $\alpha=3868335181/5000000000$ and
$$\alpha-A_*=0.7736670362-0.773667036=0.0000000002=2\cdot10^{-10}>0.$$
The public exponent improves the direct base $0.773667072216$ by $3.6016\cdot10^{-8}$. Joint knot, multiplier, price and intercept rebalancing leaves every exact margin above the required threshold. The internal parameter remains strictly below its public outward-rounded exponent. Storage remains $O(n)$ per server and combined, preprocessing $O(n^2)$, and the fixed fallback covers bounded lengths.

