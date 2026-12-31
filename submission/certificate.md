# Direct-Audit Certificate

This is a verifier-facing index to `proof.md`, `root.md`, `hidden.md`, and `rates.md`. It changes no algorithm or bound. Printed parameters are exact decimals. An interval $[a,b]$ below contains the corresponding 150-digit outward-rounded value; an integer floor/ceiling is in the stated units. No numerical row replaces a symbolic proof: each row merely makes the stated finite checks directly auditable.

## 0. Executive delta and audit roadmap

The candidate keeps **the same single uniform protocol** for all six claims. Claim `T` is proved by the root/hidden lists (proof §§3–8), `S` and `P` by proof §9 storage/setup billing, `C` and `U` by the same list lengths plus communication/server billing, and `L` by the client billing. Privacy and correctness are respectively proof §9 with root §4.6/hidden §3.4, and proof §§5–7 with root §4.4. All six manifest claims point here.

| Item | direct base `a05f5a2a` | this candidate | exact consequence |
|---|---:|---:|---|
| public $\alpha$ | $0.77366718$ | $19341677/25000000=0.77366708$ | strict $10^{-8}$ below $0.77366709$ |
| internal $A_*$ | $0.77366717$ | $0.773667074$ | $\alpha-A_*=6\cdot10^{-9}>0$ |
| Stage-2 deferral $a_2$ | $.077$ | $.075$ | shorter retained-source window |
| quartet routing | all $F_s$ in pairs; quartets singleton-only | terminal $F_{s,4}=\lfloor\omega_4(D)\ell\rfloor$ spares to quartets | separate mixed pools, one joint type |
| $(C_0,C_1)$ | $(.086867,.085571)$ | $(.08685845,.08556245)$ | each drops $855\cdot10^{-8}$ |
| $(C_2,C_3)$ | $(.087463,.086087)$ | unchanged | root price tensors unchanged |
| minimum hidden margin | $2982\cdot10^{-8}$ | $223\cdot10^{-8}$ | still $>10^{-6}>2^{-35}+10^{-10}$ |
| maximum opposite root sum | $195983928752$ | $195983631666$ | units $10^{-11}$ |
| $\psi_0$ | $0.97991964376$ | $0.97991815833$ | strict certified ceiling |
| equation (15) lower end | $3.9031839\cdot10^{-8}$ | $6.94218975301133537\cdot10^{-10}$ | $>50/K=5\cdot10^{-19}$ |

The seven width knots are unchanged. In order $D=0,.068,.09,.11,.13554,.15756,.19$: $\kappa$ changes from $(0,.4275,.472,.514714,.550656,.577586,.61472)$ to $(0,.4275,.473,.515914,.552556,.5785,.616)$; $\rho$ from $(0,0,0,.115,.251755,.288101,.236)$ to $(0,0,0,.155,.318,.443,.39)$; the new $\omega_4$ is $(0,0,0,0,0,.28307,.31102)$; and $\kappa_C$ is $(0,.4275,.3612,.298286,.236104,.18814,.1182)$. Trials use $\lambda=(.8688613,.49,.4445003,.3662262,.347436,.3232622,0,.1058,0)$, $(\beta_2,\beta_3)=(.181798,.074877)$ in trials 0–5 and $(.208,.075506)$ in trial 6.

**Fast route.** Check §1 capacities; §2 densities/prices/discount; §3 ledger and the two low-margin expanded groups; §4 all 96 root cells plus curvature; §5 equation (15). The 55-row ledger is an index, not an instruction to recompute 717 columns: `column-ledger-a.md` and `column-ledger-b.md` print **every** column's upper $L$, four lower $C_u$ values, and four full-precision margin floors. The complete review is self-contained in these submission files; no verifier script is assumed available to the mathematical reviewer.

## 1. Fixed-spare routing: exact capacities

In the mixed layout ($i=1,D\ge.09$), put $m_3=\lfloor.124\ell\rfloor$, $B_o=\ell-d-m_3$, $B_4=\lfloor\rho\ell\rfloor$, $B_2=B_o-B_4$, $F_s=d+k+r_2$, and $F_{s,4}=\lfloor\omega_4(D)\ell\rfloor$. The deferred-then-spare list is split after $F_{s,2}=F_s-F_{s,4}$ entries. The cut in the fixed spare bin is at $d+k-F_{s,4}$. Thus the pair and quartet singleton completions have **exact integer sizes**
$$P_2=2B_2-F_{s,2},\qquad P_4=4B_4-F_{s,4}.$$
The source is chosen first and these two windows next, disjointly. Since $0\le r_2\le.075\ell+O(1)$, table column `pair slack` is a limiting lower bound for $P_2/\ell$ after subtracting $r_2/\ell$; column `P4 rate` is the limiting value of $P_4/\ell$. All are nonnegative at every mixed knot, with positive slack wherever needed to absorb bounded rounding. For the earlier knots the mixed layout is disabled; the negative $D=0$ spare-margin entry is irrelevant because $F_{s,4}=0$ there.

| $D$ | $b_2=.876-D-\rho$ | $b_4=\rho$ | pair slack $2b_2-(D+\kappa+.075-\omega_4)$ | P4 rate $4b_4-\omega_4$ | spare margin $\kappa-.02-\omega_4$ | control margin $.9242-D-\kappa-\kappa_C$ | source+groups $.124+2b_2+4b_4$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.00000 | 0.876000 | 0.000000 | 1.677000 | 0.000000 | -0.020000 | 0.924200 | 1.876000 |
| 0.06800 | 0.808000 | 0.000000 | 1.045500 | 0.000000 | 0.407500 | 0.001200 | 1.740000 |
| 0.09000 | 0.786000 | 0.000000 | 0.934000 | 0.000000 | 0.453000 | 0.000000 | 1.696000 |
| 0.11000 | 0.611000 | 0.155000 | 0.521086 | 0.620000 | 0.495914 | 0.000000 | 1.966000 |
| 0.13554 | 0.422460 | 0.318000 | 0.081824 | 1.272000 | 0.532556 | 0.000000 | 2.240920 |
| 0.15756 | 0.275440 | 0.443000 | 0.022890 | 1.488930 | 0.275430 | 0.000000 | 2.446880 |
| 0.19000 | 0.296000 | 0.390000 | 0.022020 | 1.248980 | 0.284980 | 0.000000 | 2.276000 |

At every knot, pair slack exceeds $.018$, quartet completion is nonnegative, the quartet-spare segment ends at least $.02\ell$ before the spare bin ends, and control margin is nonnegative. Because each expression is affine between knots, the strict interior slack survives. Exact floors change these rates by only $O(1/\ell)$. In particular $.9242<.925$ supplies an additional $.0008\ell$ guard beyond the tabulated margin, proving $m=\ell-d-k\ge k_C+.075\ell$ after rounding. Also source+groups is below $2.45<3$, while hidden §3.2 proves $n_s\ge3\ell$ eventually in A; therefore all three singleton windows fit. The condition $0\le F_{s,4}\le d+k$ follows from $\omega_4<\kappa$.

**Independent affine controls; no omitted switch.** The schedule $\kappa_C$ is defined directly by interpolation in hidden §3.2, rather than by $\min(\kappa,.9242-D-\kappa)$. In knot order, the exact control slacks $\kappa-\kappa_C$ are $(0,0,.1118,.217628,.316452,.39036,.4978)$ and the capacity margins $.9242-D-\kappa-\kappa_C$ are $(.9242,.0012,0,0,0,0,0)$, all nonnegative. On any knot interval write $D=(1-t)D_q+tD_{q+1}$. Independent interpolation gives $r(D)=(1-t)r(D_q)+tr(D_{q+1})$ for $r=\kappa,\rho,\omega_4,\kappa_C$, so both control inequalities are the same convex combination of their two endpoint inequalities and hold everywhere on that interval. Explicitly, on all of $[.068,.09]$,
$$\kappa_C=.4275-\frac{663}{220}(D-.068),\qquad\kappa-\kappa_C=\frac{559}{110}(D-.068)\ge0,$$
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
| 0L0 | 18 | 1314284 | 4391441 | 927352 | 3714 | 3714 |
| 0L1 | 18 | 1160407 | 4401772 | 695471 | 18719 | 18719 |
| 0R0 | 18 | 860701 | 4784011 | 135419 | 26067 | 26067 |
| 0R1 | 18 | 937811 | 4805852 | 232395 | 109725 | 109725 |
| 1L0 | 18 | 516399 | 1499249 | 321647 | 114387 | 114387 |
| 1L1 | 18 | 550333 | 1493866 | 404011 | 124596 | 124596 |
| 1R0 | 18 | 405444 | 1598048 | 119805 | 19169 | 19169 |
| 1R1 | 18 | 455359 | 1606945 | 214741 | 64213 | 64213 |
| 2L0 | 18 | 256109 | 985444 | 49845 | 2008 | 2008 |
| 2L1 | 18 | 291291 | 965178 | 103773 | 106948 | 103773 |
| 2L2 | 9 | 2017533 | 1733310 | 2390170 | 780867 | 780867 |
| 2L3 | 9 | 1204880 | 1669997 | 1221765 | 106948 | 106948 |
| 2L4 | 9 | 1088337 | 1745391 | 1029370 | 678639 | 678639 |
| 2R0 | 18 | 248504 | 1171283 | 18650 | 223 | 223 |
| 2R1 | 18 | 350999 | 1143114 | 113804 | 61217 | 61217 |
| 2R2 | 9 | 766709 | 948148 | 901920 | 763098 | 763098 |
| 2R3 | 9 | 348935 | 1275421 | 111728 | 73505 | 73505 |
| 2R4 | 9 | 250590 | 1203606 | 20749 | 15370 | 15370 |
| 3L0 | 18 | 162478 | 131594 | 32415 | 29911 | 29911 |
| 3L1 | 18 | 182261 | 19568 | 41928 | 285224 | 19568 |
| 3L2 | 9 | 383695 | 63421 | 559577 | 3648577 | 63421 |
| 3L3 | 9 | 180404 | 276693 | 40057 | 935823 | 40057 |
| 3L4 | 9 | 164363 | 133455 | 31825 | 57490 | 31825 |
| 3R0 | 18 | 199616 | 207784 | 16231 | 3525 | 3525 |
| 3R1 | 18 | 297526 | 159031 | 106478 | 57798 | 57798 |
| 3R2 | 9 | 511826 | 62524 | 727771 | 2487947 | 62524 |
| 3R3 | 9 | 293752 | 436320 | 102550 | 160409 | 102550 |
| 3R4 | 9 | 203383 | 348013 | 34511 | 29025 | 29025 |
| 4L0 | 18 | 218501 | 10869 | 20671 | 28535 | 10869 |
| 4L1 | 18 | 280314 | 37429 | 42652 | 45495 | 37429 |
| 4L2 | 9 | 409473 | 155156 | 459165 | 4147192 | 155156 |
| 4L3 | 9 | 276650 | 214371 | 38832 | 41752 | 38832 |
| 4L4 | 9 | 239389 | 168662 | 30121 | 24159 | 24159 |
| 4R0 | 18 | 206968 | 71698 | 14678 | 23092 | 14678 |
| 4R1 | 18 | 324558 | 64602 | 144662 | 56297 | 56297 |
| 4R2 | 9 | 1037506 | 616093 | 1163444 | 3692120 | 616093 |
| 4R3 | 9 | 467350 | 661841 | 124951 | 443863 | 124951 |
| 4R4 | 9 | 428985 | 630434 | 93310 | 286413 | 93310 |
| 5L0 | 18 | 208121 | 844 | 1433 | 1021719 | 844 |
| 5L1 | 18 | 287114 | 17668 | 60823 | 1889017 | 17668 |
| 5L2 | 9 | 926020 | 698536 | 932961 | 5758126 | 698536 |
| 5L3 | 9 | 480398 | 535376 | 91994 | 1888085 | 91994 |
| 5L4 | 9 | 484845 | 432159 | 135366 | 1023388 | 135366 |
| 5R0 | 18 | 262085 | 15574 | 12144 | 14702 | 12144 |
| 5R1 | 18 | 380347 | 129193 | 122699 | 413917 | 122699 |
| 5R2 | 9 | 5734128 | 5161520 | 5826160 | 8750261 | 5161520 |
| 5R3 | 9 | 603425 | 736582 | 100950 | 413922 | 100950 |
| 5R4 | 9 | 574439 | 702338 | 68835 | 58418 | 58418 |
| 6C0 | 18 | 1574 | 61436 | 1574 | 63550 | 1574 |
| 6C1 | 18 | 13331 | 14160 | 13331 | 423387 | 13331 |
| 6C2 | 9 | 4225800 | 3710224 | 4225800 | 4903712 | 3710224 |
| 6C3 | 9 | 59559 | 605450 | 59559 | 47825 | 47825 |
| 6C4 | 9 | 66871 | 430176 | 66871 | 328935 | 66871 |
| 7 | 4 | 88124313 | 95999248 | 88124313 | 134243214 | 88124313 |
| 8C | 2 | 93361210 | 103832176 | 93361210 | 144601807 | 93361210 |

Only `2R0` and `5L0` have a row floor below $1000\cdot10^{-8}$. Their binding columns are expanded below. Every displayed scalar is an outward interval at $10^{-10}$; `margin floor` is in $10^{-8}$ units. Coordinates are $(D,l,m,u_2,u_3,i,j,\text{position})$ with $e=.0751$, $N=1-3e$, and $j=0$. These rows supply all inputs to (26): $N\Phi_\lambda(A_0)$, $P_F,v_{01},v_{02}$, then $T_0,T_1,t_u,Z_u$, and finally $C_u=-(b_*+Z_u)/2$. The integer $B_*,\Gamma$ for each key is in `rates.md`; $b_*=10^{-7}B_*-10^{-8}\mathrm{shift}$ and $\gamma=10^{-7}\Gamma$.

### Group 2R0

**u0; coordinates** $D=0.11,l=0,m=0.074877,u_2=0.075,u_3=0,i=1,j=0,0$; $B_*=-24333349,\Gamma=-17700$.

- $A_0=[0.1998542485,0.1998542486]$; $N\Phi_\lambda(A_0)=[0.0792688331,0.0792688332]$; $P_F=[0.1687995750,0.1687995751]$.
- $c_*=[0.0516761958,0.0516761959]$, $v_{01}=[0.5374896427,0.5374896428]$, $v_{02}=[0.2096147160,0.2096147161]$; then $T_0=[1.8380811092,1.8380811093],T_1=[1.6166814515,1.6166814516]$ and $t_u=[0.5587561813,0.5587561814]$.
- $b_*=-2.4530799600$, $Z_u=[-0.9099684635,-0.9099684634]$, hence $C_u=[1.6815242117,1.6815242118]$; $L=[1.6790391634,1.6790391635]$.
- Therefore $C_u-L=[0.0024850482,0.0024850483]$, and **margin floor = 248504**; the published row value is 248504.

**u1; coordinates** $D=0.11,l=0.181798,m=0,u_2=0,u_3=0.124,i=0,j=0,0$; $B_*=-24260765,\Gamma=1238934$.

- $A_0=[0.1772291935,0.1772291936]$; $N\Phi_\lambda(A_0)=[0.0701088483,0.0701088484]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0058334855,0.0058334856]$, $v_{01}=[0.5220741167,0.5220741168]$, $v_{02}=[0.2822259708,0.2822259709]$; then $T_0=[1.8742965393,1.8742965394],T_1=[1.6257724548,1.6257724549]$ and $t_u=[0.6865756014,0.6865756015]$.
- $b_*=-2.4479679000$, $Z_u=[-0.9130523491,-0.9130523490]$, hence $C_u=[1.6805101245,1.6805101246]$; $L=[1.6687972884,1.6687972885]$.
- Therefore $C_u-L=[0.0117128361,0.0117128362]$, and **margin floor = 1171283**; the published row value is 1171283.

**u2; coordinates** $D=0.11,l=0,m=0.074877,u_2=0.075,u_3=0,i=1,j=0,0$; $B_*=-24333349,\Gamma=-17700$.

- $A_0=[0.1998542485,0.1998542486]$; $N\Phi_\lambda(A_0)=[0.0792688331,0.0792688332]$; $P_F=[0.1687995750,0.1687995751]$.
- $c_*=[0.0516761958,0.0516761959]$, $v_{01}=[0.5374896427,0.5374896428]$, $v_{02}=[0.2096147160,0.2096147161]$; then $T_0=[1.8380811092,1.8380811093],T_1=[1.6166814515,1.6166814516]$ and $t_u=[0.4964799086,0.4964799087]$.
- $b_*=-2.4530799600$, $Z_u=[-0.9053713839,-0.9053713838]$, hence $C_u=[1.6792256719,1.6792256720]$; $L=[1.6790391634,1.6790391635]$.
- Therefore $C_u-L=[0.0001865084,0.0001865085]$, and **margin floor = 18650**; the published row value is 18650.

**u3; coordinates** $D=0.11,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-24322113,\Gamma=350026$.

- $A_0=[0.1769404093,0.1769404094]$; $N\Phi_\lambda(A_0)=[0.0699922380,0.0699922381]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0058330983,0.0058330984]$, $v_{01}=[0.4852146270,0.4852146271]$, $v_{02}=[0.2645303296,0.2645303297]$; then $T_0=[1.8498657465,1.8498657466],T_1=[1.6213454209,1.6213454210]$ and $t_u=[0.8940731209,0.8940731210]$.
- $b_*=-2.4541027000$, $Z_u=[-0.9076605829,-0.9076605828]$, hence $C_u=[1.6808816414,1.6808816415]$; $L=[1.6808794038,1.6808794039]$.
- Therefore $C_u-L=[0.0000022376,0.0000022377]$, and **margin floor = 223**; the published row value is 223.

### Group 5L0

**u0; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0,u_3=0.124,i=0,j=0,0$; $B_*=-25288641,\Gamma=711398$.

- $A_0=[0.1774560734,0.1774560735]$; $N\Phi_\lambda(A_0)=[0.0703344028,0.0703344029]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036933103,0.0036933104]$, $v_{01}=[0.4636625655,0.4636625656]$, $v_{02}=[0.2562379162,0.2562379163]$; then $T_0=[1.6975789151,1.6975789152],T_1=[1.4974320395,1.4974320396]$ and $t_u=[0.5496444477,0.5496444478]$.
- $b_*=-2.5507555000$, $Z_u=[-1.1647988928,-1.1647988927]$, hence $C_u=[1.8577771963,1.8577771964]$; $L=[1.8556959861,1.8556959862]$.
- Therefore $C_u-L=[0.0020812102,0.0020812103]$, and **margin floor = 208121**; the published row value is 208121.

**u1; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25370602,\Gamma=187632$.

- $A_0=[0.1771673519,0.1771673520]$; $N\Phi_\lambda(A_0)=[0.0702173766,0.0702173767]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036930439,0.0036930440]$, $v_{01}=[0.4268033172,0.4268033173]$, $v_{02}=[0.2385422750,0.2385422751]$; then $T_0=[1.6831790906,1.6831790907],T_1=[1.5000932191,1.5000932192]$ and $t_u=[0.6796175244,0.6796175245]$.
- $b_*=-2.5589516000$, $Z_u=[-1.1766104219,-1.1766104218]$, hence $C_u=[1.8677810109,1.8677810110]$; $L=[1.8677725650,1.8677725651]$.
- Therefore $C_u-L=[0.0000084458,0.0000084459]$, and **margin floor = 844**; the published row value is 844.

**u2; coordinates** $D=0.15756,l=0.181798,m=0,u_2=0.075,u_3=0.124,i=0,j=0,0$; $B_*=-25370602,\Gamma=187632$.

- $A_0=[0.1771673519,0.1771673520]$; $N\Phi_\lambda(A_0)=[0.0702173766,0.0702173767]$; $P_F=[0.1685509742,0.1685509743]$.
- $c_*=[0.0036930439,0.0036930440]$, $v_{01}=[0.4268033172,0.4268033173]$, $v_{02}=[0.2385422750,0.2385422751]$; then $T_0=[1.6705394195,1.6705394196],T_1=[1.4959691866,1.4959691867]$ and $t_u=[0.4906684032,0.4906684033]$.
- $b_*=-2.5589516000$, $Z_u=[-1.1766221986,-1.1766221985]$, hence $C_u=[1.8677868992,1.8677868993]$; $L=[1.8677725650,1.8677725651]$.
- Therefore $C_u-L=[0.0000143342,0.0000143343]$, and **margin floor = 1433**; the published row value is 1433.

**u3; coordinates** $D=0.15756,l=0,m=0,u_2=0.075,u_3=0.124,i=1,j=0,0$; $B_*=-25380745,\Gamma=541183$.

- $A_0=[0.2096362268,0.2096362269]$; $N\Phi_\lambda(A_0)=[0.0834307080,0.0834307081]$; $P_F=[0.1699250014,0.1699250015]$.
- $c_*=[0.0329329716,0.0329329717]$, $v_{01}=[0.4180328704,0.4180328705]$, $v_{02}=[0.1932578039,0.1932578040]$; then $T_0=[1.6491625871,1.6491625872],T_1=[1.5033319896,1.5033319897]$ and $t_u=[0.8865749466,0.8865749467]$.
- $b_*=-2.5480845000$, $Z_u=[-1.1982534214,-1.1982534213]$, hence $C_u=[1.8731689606,1.8731689607]$; $L=[1.8629517673,1.8629517674]$.
- Therefore $C_u-L=[0.0102171933,0.0102171934]$, and **margin floor = 1021719**; the published row value is 1021719.

The lower end of every one of the 2868 certified margins exceeds $10^{-6}$, which exceeds $2^{-35}+10^{-10}$. The minimum is $223\cdot10^{-8}$ at `2R0/u3`; there is no rounding borderline requiring the reviewer to infer extra digits.

## 4. Root unit cells and curvature

Each root trial has 24 cells: $j=0,1,2,3$; type `a` is $(n_j,h_j,s_j)=(1,0,0)$ with bits $(0,U_j)$, type `b` is $(1,1,0)$ with bits $(1,V_j)$, type `c` is $(1,1,1)$ with bits $(1,1-V_j)$; and $X=0,1$. For every cell the following gives the complete interval for $\lfloor10^{11}\mathcal L\rfloor$ and $\lceil10^{11}\mathcal L\rceil$ in `lo,hi`, plus its group ceiling $q$ from `proof.md`. `ab` names the two marginal bits used to select $q$. Hence all 96 cells are directly checked against $q-25\le10^{11}\mathcal L\le q$; no cell reconstruction is needed.

### Root trial 0

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91257591262 | 91257591263 | 91257591266 |
| j0a X1 | 00 | 91257591261 | 91257591262 | 91257591266 |
| j0b X0 | 10 | 109992484269 | 109992484270 | 109992484270 |
| j0b X1 | 10 | 109992484269 | 109992484270 | 109992484270 |
| j0c X0 | 11 | 104726040394 | 104726040395 | 104726040396 |
| j0c X1 | 11 | 104726040394 | 104726040395 | 104726040396 |
| j1a X0 | 01 | 85991147386 | 85991147387 | 85991147387 |
| j1a X1 | 01 | 85991147386 | 85991147387 | 85991147387 |
| j1b X0 | 11 | 104726040394 | 104726040395 | 104726040396 |
| j1b X1 | 11 | 104726040394 | 104726040395 | 104726040396 |
| j1c X0 | 10 | 109992484265 | 109992484266 | 109992484270 |
| j1c X1 | 10 | 109992484265 | 109992484266 | 109992484270 |
| j2a X0 | 00 | 91257591265 | 91257591266 | 91257591266 |
| j2a X1 | 00 | 91257591264 | 91257591265 | 91257591266 |
| j2b X0 | 11 | 104726040393 | 104726040394 | 104726040396 |
| j2b X1 | 11 | 104726040392 | 104726040393 | 104726040396 |
| j2c X0 | 10 | 109992484264 | 109992484265 | 109992484270 |
| j2c X1 | 10 | 109992484263 | 109992484264 | 109992484270 |
| j3a X0 | 01 | 85991147383 | 85991147384 | 85991147387 |
| j3a X1 | 01 | 85991147382 | 85991147383 | 85991147387 |
| j3b X0 | 10 | 109992484269 | 109992484270 | 109992484270 |
| j3b X1 | 10 | 109992484268 | 109992484269 | 109992484270 |
| j3c X0 | 11 | 104726040395 | 104726040396 | 104726040396 |
| j3c X1 | 11 | 104726040394 | 104726040395 | 104726040396 |

### Root trial 1

| cell | ab | lo | hi | group q |
|---|---|---:|---:|---:|
| j0a X0 | 00 | 91250312950 | 91250312951 | 91250312955 |
| j0a X1 | 00 | 91250312950 | 91250312951 | 91250312955 |
| j0b X0 | 10 | 110024567286 | 110024567287 | 110024567291 |
| j0b X1 | 10 | 110024567286 | 110024567287 | 110024567291 |
| j0c X0 | 11 | 104733318702 | 104733318703 | 104733318711 |
| j0c X1 | 11 | 104733318702 | 104733318703 | 104733318711 |
| j1a X0 | 01 | 85959064374 | 85959064375 | 85959064375 |
| j1a X1 | 01 | 85959064374 | 85959064375 | 85959064375 |
| j1b X0 | 11 | 104733318710 | 104733318711 | 104733318711 |
| j1b X1 | 11 | 104733318710 | 104733318711 | 104733318711 |
| j1c X0 | 10 | 110024567285 | 110024567286 | 110024567291 |
| j1c X1 | 10 | 110024567286 | 110024567287 | 110024567291 |
| j2a X0 | 00 | 91250312954 | 91250312955 | 91250312955 |
| j2a X1 | 00 | 91250312954 | 91250312955 | 91250312955 |
| j2b X0 | 11 | 104733318703 | 104733318704 | 104733318711 |
| j2b X1 | 11 | 104733318703 | 104733318704 | 104733318711 |
| j2c X0 | 10 | 110024567281 | 110024567282 | 110024567291 |
| j2c X1 | 10 | 110024567281 | 110024567282 | 110024567291 |
| j3a X0 | 01 | 85959064369 | 85959064370 | 85959064375 |
| j3a X1 | 01 | 85959064369 | 85959064370 | 85959064375 |
| j3b X0 | 10 | 110024567290 | 110024567291 | 110024567291 |
| j3b X1 | 10 | 110024567290 | 110024567291 | 110024567291 |
| j3c X0 | 11 | 104733318706 | 104733318707 | 104733318711 |
| j3c X1 | 11 | 104733318706 | 104733318707 | 104733318711 |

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
| 0 | 91257591266 | 85991147387 | 109992484270 | 104726040396 | 195983631662 | 195983631657 |
| 1 | 91250312955 | 85959064375 | 110024567291 | 104733318711 | 195983631666 | 195983631666 |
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

The suffix parameters have the $10^{-15}$ floors $M_0:2154578748313062$, $M_1:4558264085275095$, $V:789163583549128$, $B:505403224524207$, $W:747161748571644$, $p:373345038692966$, $Q:687028316533049$. Thus $Q<Q_{\rm up}=.68702831653305$. The maximum opposite sum is $195983631666$, giving $\mathcal J<.97991815833$; the other prices are $1+t(.087463)-.194G=.97657321039198$ and $.805+t=.97873466$. Therefore $\psi_0=.97991815833$ is a strict ceiling.

Using $t=.17373466$, $K=10^{20}$, $A_*=.773667074$, and $z_*=1-A_*=.226332926$:

1. $(1+t)A_*=0.908079860054584840000$.
2. $1+t+(\psi_0+100/K)/2=1.663693739165000000500$.
3. $z_*[1+t+(\psi_0+100/K)/2]=0.376548671953095246903$.
4. $A_*Q_{\rm up}=0.531531187407270617795$.
5. Directed subtraction uses the lower end of the first product and **upper** ends of both subtracted products: $0.908079860054584840000-0.376548671953095246904-0.531531187407270617796=0.000000000694218975301>0.0000000000000000005=50/K$. The last digits can therefore be one unit above the displayed product floors.

This is the condition that multiplies $m$ in proof §8. Also $2v(1+t)=6.28428919138491884<50$, $3z_*=.678998778<.68$, and $2d/m\to z_*$, $h/m\to z_*/2$, $N/m\to A_*$. Hence every correction list, the root list, and all implied $T,C,U,L$ work are $2^{A_*m+o(m)}$. Since $m=\lceil\log n\rceil+1$, any $\alpha>A_*$ converts this to $n^{\alpha+o(1)}$.

Exactly, $\alpha=19341677/25000000$ and
$$\alpha-A_*=0.77366708-0.773667074=0.000000006=\frac3{500000000}>0.$$
The certified $6.94\cdot10^{-10}$ equation-(15) margin alone could justify moving $A_*$ down by only about $3.23\cdot10^{-10}$; it cannot support a $10^{-8}$ public gap or a lower public $\alpha$ without a new optimization. We therefore retain the already verified parameters rather than insert an unsupported tighter claim. Storage remains $O(n)$ per server and combined, preprocessing $O(n^2)$, and the fixed fallback covers bounded lengths.

