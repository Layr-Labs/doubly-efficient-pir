"""Exact cover witnesses. Unpack to inspect the two ASCII tables."""
from base64 import b85decode
from lzma import decompress

DUAL = {
    (4, 1): (1, 1, 1, 1),
    (4, 2): (1, 1, 2, 3),
    (5, 1): (1, 1, 1, 1, 1),
    (5, 2): (1, 1, 2, 2, 3),
    (6, 2): (1, 1, 2, 2, 3, 3),
    (6, 3): (1, 2, 3, 4, 5, 6),
    (7, 2): (1, 1, 1, 2, 2, 3, 3),
    (7, 3): (1, 2, 3, 4, 5, 6, 7),
    (8, 3): (1, 1, 2, 3, 4, 5, 6, 7),
    (8, 4): (1, 2, 4, 7, 8, 11, 13, 14),
    (9, 2): (1, 1, 1, 2, 2, 2, 3, 3, 3),
    (9, 3): (1, 1, 2, 2, 3, 4, 5, 6, 7),
    (9, 4): (1, 2, 3, 4, 5, 8, 9, 14, 15),
    (10, 3): (1, 1, 2, 2, 3, 4, 4, 5, 6, 7),
    (10, 4): (1, 2, 3, 4, 5, 6, 8, 9, 14, 15),
    (11, 4): (1, 2, 3, 4, 5, 6, 8, 9, 10, 13, 14),
    (12, 4): (4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15),
    (12, 5): (16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28),
    (13, 5): (16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28),
    (14, 5): (16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29),
    (15, 5): (16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30),
}

# The two tables are ASCII; their only separator is a zero byte.
_TABLE = (
    b'{Wp48S^xk9=GL@E0stWa761SMbT8$j;4r!iBV7Om6vZ*)T|6xzez(0a92&$@6*uO)0U(=&vJ6{qYA%iqWqbPE+GBl8'
    b'4iz6}Vgj^K3P4Gp3_xoEQ*c67;AVidnf~8i{_+)4UK=^2ho*ZgHnDtO&4%V1Fi}psnhld7qgJ`~{N0y)Q9^hI%r>;i'
    b'$S1<A`dJ$J>AhWv!dK@cmaR{(WbzS7$%B9a>Ol<!zZB6tsa-jX{t@L^zF0h7y2nP!dPwW44;k6>%wMU{FSn{KtuX_j'
    b'2Av3q2oZ|3YNs3f;Z5Ts@hBU>d+xz32o6++GGAl>$yNda;U!X^Bz4^5I(sR;->@pE%ERiKvpzvvVfd>mmUC5G&ALau'
    b'$=N8pYO+BJk^VqRHK6iPlJw*`z*&HPZ?8R`Tm;xeZu%|6*yc^3KgbO0#Fh92B-s%DtRyxlE9_Py@9P#!ZSpww@6G&a'
    b'42YHu0-?<uh%`kg&u|d?f*_}d8D4|3(g0KL9!7*65=X>+iT*jXwc-;{tuQ)fz$UdfUW(Z<SiJu1P3mf(Pi#|)=2s`8'
    b'^_1epVZ}uw^E44F?hu!YD6omgV^dB=2VGPP6?ACRtZqF(jb@h~X97JgD}$`n5ZkK_8$+)P&d8JyEu2b`sZfUOP)rme'
    b'{eFLd0CH7y&zq{C-!R1$0(fy?ll}wVV{*%i@&HM|6%URmB#7yGW|5+l#uW*~W_BXn%n!Y_-s>)zs_?%8>@9`=`JxQv'
    b'mKyP6h>pUj=z)&NzNMDYgP73t5miZQ%EAmf*|v2fKzY#DQY~M|MF-anZOR>!0*Y)u)`n>~Vg7PFkChHF!SiQv0n>>o'
    b'A=F)z_sIMm-uJ~}=Dj&^siu1(G}P&On-D()Ty2iY^`)6jh+jEvK7h>ZZlu5E?5`nWTn9&JVkt+YbPQU3@1w4?4UP@{'
    b'h0>yTA$lChVrcsVvDzsB{~l-vOEytc3lxd<g8m)3{GBi%Qj~>n5oh-;nOti8Csa6g^m>h2C-{FD3KaS*2|tuBGh_|C'
    b'g8!*TVZ2;hJ;wIrZqx*zPYkX(RePpSibq6bnqhUw3`21FpVcr>0=OO{p=SQt17-v&)D#lI%7MMyg#G0!{)t;&g%`Yp'
    b'H{D@?K?>pmovl)J>E>xy#)yh#YJXmFraSqp-@V1)qGZtyumoyHYX1J_;-v2&Gt#5g_l3>EY|h3M6rNWi12#pxoKBXd'
    b'f5zGI6)R0}AxZrS`;Eepa3tK~`Ki~zM8#Y(_LW(4V+vCO)X9UDe>SckAqGV2k#n;~po^N8pgRv1ehvyFwX5DZW<}BW'
    b'2RR@qQ4I_g58hpnBA5KvS%g{&ObBwQMW#4yfE=(irJ6$i3F|#TV)+fpikXr?A`<{zcer{MwdNgr;2AU36iB<Mw&bfa'
    b'M)`L7-|&9|W1vk#6%Nx+fX;i?FEC;Lxybe=M8&u)zP-QI9KJce)4*2D#f}o*@LBI)?;9*KsV_uJ;_pwD3tqAVpoLNT'
    b'lR%iT=Vt0e6#fDu+^$Kpwd;k_eY*<gfYD9!dA|S=5j9{d$=o-CrS%8`IN@MUk2J%}MggEhZH0W_%F`Yd=A=eGqrX4Q'
    b'NYzhk-EITcFu3s1+6z;}bAzWzDEYCTXwB@6JwTVdXDbpnj;fGGZG;@Xyb>{<APZjk<SI%@UYe~h*I_p1w67%k%83%+'
    b'd~Tru?qX=q(^xwb(!!cZZs@IuhVl-CiY3Z8D?JP;+a|ZDMXuY}_8>{jObPsvsZ%iW10@t`*PxJQ8S1=qk1p0#g`#h-'
    b'Sz!}ZV!4FTpy{@FoDh;1;Qy|n{Z1pW8+cB8+#U{Vpv1!iBh2K>1MaJ}>*%EqOsI^+)QYO5*YnsS$Nsz>b0by3?b2Tj'
    b'CvHr3$;N1Qu6_PqfC|1(M50hS<eR=X>Z826d?7f&8_3u&&}vED%4p1yTBG{|t$JF_v8}$tWjNSotS+&%r7JjKOA)~D'
    b'MPMjE|HboPov3IlP@;z>l~Ow|U^53()E-kwT1%25|AS)-6;2Dr(m1QPzV>ZfH;Ib8vZ3;~oNxvRL_a=5w%_<14qp+0'
    b'nv4P(qG+55@-W+NU3fL)c&F>apa;OQyS>wpTWl*>^?*i6sh4G3U7$V)gP$UO&KTIyiZcGb108={7%dOo#cure?o}at'
    b'x+Sg{#j+wJ^{${`xz4wXqTX(a=dRV;qkKpK>Dtuh7q+0Ft_#9d2VAsA@M0dPOxJn;+=xfl!@Rh{U6}CboEY%Hq%gh!'
    b'8(scz%AWT3>hF{823gTL?|AaoEq6r!j4bA*``FyHRBftSiNI@IrJhgW^ojE3`J0#gf-NsTM-V%6(8n_)c8TgC;qsdJ'
    b'hSi~x&hWv=cO03o_aT!&=FVH~b|oU}CWI>(;M-Qr?{hh%bU2BjbT4=YpVy#n*>@@&nIXrKWsXY3F;7&h4H((gdQ{$Y'
    b'iX_SRerN`7@LvO0I7?sDJ@p#FfFx8gG<-C*ZA!?YDQJBj4mi{dojm~xe6LXjdQJV;b<XPf)!e|2T9%8-AF-KS_qwVW'
    b'i63}yTg0CUz};eww-n7ptWRVUAmu~$@D_6>2~~=c!+PX@GCgxcHRd9yW-ui6iBFR%p3?M=9n>n@Nm=t*^~r#BE2y}Q'
    b'@Rh>ysT8rSCL`t%5szOH;vX6VKQp3y;5Dzc>i<v0&xt2J1Um<+gj1j!VeWJ+t7N{2=+07Q_dr*B1(M&Lg}I2pkP)KR'
    b'y69FXzWE0q(Y>Sk`K+?7<wG(gJ;CG)^~g4A@u9_@T}_@XgsAT`!_ck&(#6lHXL!}u*mgSzuPMBd_{ptU8=)s8(vm$V'
    b'mh;0q*@x%1$+K0M;jjTPBptC^$CuHLOAmI~V>d<BxFI2b{jS<XHb^<JL1B{c8;p7}BV$3PiN&2Vih9u4nHFoTKk`R{'
    b'<Lkf}Fe;WF$QD}N!T3SJpdih-GAoWF0RJ<gax-UX3;n}?57FYvcmqF_9o)=}@EvCr<BxNR#`(r$62JH3-S|mPTIM`='
    b'rf?uqheab$RC^Iok(MH@Fgt_$D3^q&rLf*V^p?QVXs!oYxMi(cgXdyNtD$+S>x-gT?Gazt&$l-3dv5*mq_HgOn#N>!'
    b'ONf6GS_Lxxta+kA%xY{Lhi7hnH<=Kp6|Ko2%y5<8XT^(wMA@_?DzE=8hoYk9(<3d57N6c_bsy80E7psyH?hji*+Mwc'
    b'x(Cs~=IARTVCj}Uy<OTr^ZoJ~%LL~FZVx4fym3zVZzpM?8Lm2js}@kM(PGEIZX!Zf>_2N!g{TU>EUOsy3a3ZrW>854'
    b'rb|#t&N7MP$__Q=CjM}0aCxHdqrws*61T0)lV}-P6!rVP3#ZQX(M$`R(CmO*rxUwt)E;4*I_$j*K!I3wHd5EAsb#=p'
    b'Qj^oz#(0Mh&*ubTutW~^A`FVN5#m}En|0RxscKGB@!!*Xgfv7}N&ztY$*#8PIyJsHwHCVQ=wp>)v_<`<TM#nnfFWMZ'
    b'iH{+*+1-(7_Et&UzOa<5GdalQjnIi_hRObk$PPD%xia1fR@vx>R!5!P%IYGcX%coPZHawg&p_keMMc5kfA^NwME$5='
    b'u&yETiOEVVlS8g0TpPmq#xoH7z{@Cp+UsBQ-8D{>d&O~h1_N6Tk~xz0Ib<{+pO)g)z&!&(9Lg#4<7z+HyPe)pYmj=A'
    b'0fh2~>ZJ^k98|nuPBDrzVrb5DVM~Xeu0UQDvmkfL(&p64{%f!x7e9LAC_JXB^fb559E1Dp&jauM0)A2ghNV}gh?E;}'
    b'8h8KzOvXQn!9FbO00F-iyI}wT(|->{vBYQl0ssI200dcD'
)
PATHS, COVER = decompress(b85decode(_TABLE)).decode('ascii').split(chr(0))
