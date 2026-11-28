#set document(title:"Convergence of elementary cellular automaton Rule 45 under a left-to-right sequential update",author:"Anthony DeMarco",keywords:("elementary cellular automata","sequential dynamics","periodic words","fixed points"))
#let ink=rgb("#172b2c")
#let accent=rgb("#22514f")
#let soft=rgb("#bacbc7")
#set page(paper:"us-letter",margin:(x:1.03in,top:1.03in,bottom:1.30in),footer-descent:7%,footer:context [
  #align(right)[#text(size:10pt,fill:accent)[#counter(page).display()]]
])
#set text(font:"Libertinus Serif",size:11.5pt,fill:ink,lang:"en")
#set par(justify:true,leading:0.48em,spacing:0.65em)
#show heading.where(level:1): it=>block(above:8pt,below:5pt)[#text(size:16pt,weight:"bold",fill:accent)[#it.body]]
#show raw: set text(font:"DejaVu Sans Mono",size:10pt)
#let claim(label,body)=block(above:6pt,below:5pt)[#strong(label) #body]
#let finish=box(inset:(left:4pt),stroke:none)[$square$]
#let tbl(columns,..items)=align(center,table(columns:columns,align:center+horizon,inset:(x:7pt,y:3.5pt),stroke:none,table.hline(stroke:0.65pt+accent),..items,table.hline(stroke:0.65pt+accent)))
#let mono(s)=text(font:"DejaVu Sans Mono",size:10pt,s)
#let w(s)=mono(s)

#align(center)[
  #text(size:20pt,weight:"bold",hyphenate:false)[Convergence of elementary cellular automaton Rule 45 under a left-to-right sequential update]
  #v(6pt)
  #text(size:14pt)[Anthony DeMarco] \
  #text(size:10.5pt)[November 27, 2026]
]

#block(above:10pt,below:10pt,inset:(left:12pt,right:12pt))[
*Abstract.* Donoso-Leiva, Goles, Ríos-Wilson and Sené conjectured that elementary cellular automaton Rule 45 converges under repeated left-to-right sweeps on every binary ring whose length is divisible by three. We prove their conjecture. Every initial configuration reaches one of the three rotations of the repeating pattern #w("001"). In coordinates that follow the site being updated, the ring becomes a shift register. On a periodic trajectory, the positions of equal adjacent bits are a fixed translate of the positions where a zero is followed by a one. A counting argument forces consecutive falls from one to zero to lie exactly three places apart. The ring length then determines the pattern between falls. We also give a second proof of the counting lemma and exact convergence times for small rings.

#text(size:10.5pt)[*Keywords.* Elementary cellular automata, sequential dynamics, fixed points, periodic words.]
]

= 1. The conjecture and the update convention
The order of site updates can change the periodic configurations of a cellular automaton. Macauley, McCammond and Mortveit studied which elementary rules preserve these configurations across update orders [2]. Sethi, Roy and Das studied how ring size affects convergence when sites are updated at random [3]. For Rule 45, Donoso-Leiva et al. [1] identified the three fixed configurations and proved that every start on a ring of length divisible by three can reach one of them under a suitable periodic schedule. After testing rings of six and nine sites, they conjectured that the same left-to-right sweep works from every start (arXiv version 2, §3.2.2, Conjecture 1).

Number the sites of the ring $0,1,...,n-1$, with indices taken modulo $n$. A *sweep* updates each site once in increasing order. Each update immediately replaces the center bit $c$ by $g(l,c,r)$, where $l$ and $r$ are the current values of the left and right neighbors. The table lists Rule 45 in ascending binary order.

#tbl(9,[$l c r$],[#w("000")],[#w("001")],[#w("010")],[#w("011")],[#w("100")],[#w("101")],[#w("110")],[#w("111")],table.hline(stroke:0.35pt+soft),[$g$],[1],[0],[1],[1],[0],[1],[0],[0])

#claim[Theorem 1.][Let $n=3m$ for a positive integer $m$. From every binary configuration of the $n$-site ring, repeated sweeps eventually reach a configuration fixed under each individual site update. The possible terminal configurations are exactly the repetitions of #w("001"), #w("010") and #w("100") to length $n$.]

In the terminology of [1], the left-to-right order $mu=(0,1,...,n-1)$ is therefore a $T$-universal update mode for Rule 45 on rings of length divisible by three.

MEEP (Micro Electronic Exploring Program) discovered a 16-cell memory in the HighLife cellular automaton. Studying that memory suggested the shift-register representation used below. The proof starts from the Rule 45 table above.

#pagebreak()
= 2. The moving word and its recurrent edges
Just before substep $t$, list the sites in cyclic order starting at the site about to be updated. If the list is $(a_0,...,a_(n-1))$, the list at the next substep is
$ Phi(a_0,...,a_(n-1))=(a_1,...,a_(n-1),g(a_(n-1),a_0,a_1)). $
Indeed, the previous site in physical space is the last site in this list, including when the sweep crosses site zero. Consecutive lists overlap in $n-1$ bits, so they are the successive windows $(x_t,...,x_(t+n-1))$ of a single stream. The truth table gives $g(l,c,r)=l$ if and only if $(c,r)=(0,1)$. Hence
#math.equation(block: true, numbering: "(1)", $ (x_t,x_(t+1))=(0,1) quad <==> quad x_(t+n-1)=x_(t+n). $)

The map $Phi$ is deterministic on a finite set. Every trajectory therefore enters a cycle. On that cycle the stream extends periodically in both directions. Choose a period $L>=6$ by repeating a fundamental period if necessary. Index each pattern occurrence by its starting position modulo $L$, including occurrences that cross the period boundary.

Let $R$, $F$ and $E$ be the sets of starting positions of rises #w("01"), falls #w("10") and equal adjacent pairs, respectively. The sets partition the $L$ positions. Equation (1) becomes the set identity
#math.equation(block: true, numbering: "(1)", $ E=R+(n-1) quad ("mod" L). $)

#claim[Lemma 2 (cyclic-word rigidity).][In a nonempty cyclic binary word in which the equal-edge positions are a translate of the rise positions, every gap between successive falls is exactly three.]

_Proof._ Repeat the cyclic word, if necessary, to use a period $L>=6$. Repetition preserves the translation hypothesis and the gaps between successive falls. The sum of the increments $x_(i+1)-x_i$ over a period is zero, so $|R|=|F|$. Translation gives $|E|=|R|$. Thus each set has size $L\/3>0$. Two rises cannot be adjacent, since their common bit would have to be both zero and one. Consequently no two equal edges are adjacent. Every maximal run of zeros or ones has length one or two.

The forward distance between successive rise indices is two, three or four. It is the length of the intervening run of ones plus the length of the following run of zeros. Let $a_j$ count the gaps of length $j$. The mean gap is $L\/|R|=3$, hence
$ 2a_2+3a_3+4a_4=3(a_2+a_3+a_4), quad a_2=a_4. $

For an edge set $A$, let $P_2(A)$ count the positions $i$ for which both $i$ and $i+2$ belong to $A$. Translation preserves $P_2$. Since rises are never adjacent, $P_2(R)=a_2$. For $P_2(E)$, consider a four-bit word whose first and last edges are equal pairs. The only possibilities are #w("0011") and #w("1100"), since no three consecutive bits agree. Each #w("1100") must be preceded by #w("0") and followed by #w("1"). The resulting #w("011001") marks a gap of four between rises. Conversely every such gap has this form. Writing $N(w)$ for the number of cyclic occurrences of $w$, we obtain
$ N("0011")+N("1100")=P_2(E)=P_2(R)=a_2=a_4=N("1100"). $

Thus #w("0011") never occurs. By the same run-length bound as for rises, every fall-to-fall gap has length two, three or four, and a gap of length four would contain two zeros followed by two ones (#w("0011")). All fall gaps are therefore at most three. Their mean is $L\/|F|=3$, so every one equals three. #finish

#pagebreak()
= 3. Classification of the terminal configurations

_Proof of Theorem 1._ Apply Lemma 2 to the periodic stream of any recurrent trajectory. Its period $L$ is divisible by three. Start immediately after a fall and partition the stream into disjoint blocks of three bits. Each block begins with the zero after a fall and ends with the one before the next fall, so it has the form $(0,b,1)$ for $b in {0,1}$. Number the three edge offsets from the first bit of the block.

#tbl(4,[*Block*],[*Rise offset*],[*Equal-edge offset*],[*Fall offset*],table.hline(stroke:0.35pt+soft),[#w("001")],[1],[0],[2],[#w("011")],[0],[1],[2])

A block #w("011") would place a rise at offset zero. Equation (2) would put an equal edge $n-1$ positions later. Since $n=3m$, this is offset two modulo three. Every edge at offset two is a fall, a contradiction. Thus every block is #w("001"), and the recurrent stream is its period-three repetition.

$x_(t+n)=x_t$ throughout the recurrent part because $n$ is divisible by three. At substep $t$ the physical site containing $x_t$ receives $x_(t+n)$, so its value stays fixed. The physical configuration is a cyclic rotation of an $n$-bit window in the repeated word, hence one of the three stated phases. Conversely, the only centered neighborhoods in these phases are #w("100"), #w("001") and #w("010"). Rule 45 preserves their center bits. Each phase is attainable by starting in it. #finish

*Example and scope.* With six physically labeled sites and the leftmost bit at site zero, the trajectory from the all-zero ring at successive sweep boundaries is
#align(center)[#w("000000") $arrow.r$ #w("101011") $arrow.r$ #w("001101") $arrow.r$ #w("001001").]
The update order matters even for this six-site test. From the same start, a right-to-left sweep repeated indefinitely enters a cycle of length five. Simultaneous updates give a cycle of length two. These outcomes distinguish the three schedules in a simulator.

= 4. A local certificate for Lemma 2

The following finite identity supplies a second proof of the gap conclusion. It uses the preliminary facts that the density of falls is one third and that no three consecutive bits are identical. Both facts follow immediately from the translation hypothesis, as at the start of Lemma 2.

Given an admissible five-bit word $w=x_0 x_1 x_2 x_3 x_4$ (containing no #w("000") or #w("111")), let $e_i,r_i,f_i$ indicate an equal edge, a rise and a fall at offsets $0<=i<=3$. Put $u=x_0 x_1 x_2 x_3$ and $v=x_1 x_2 x_3 x_4$. Define a potential $H$ on the ten admissible four-bit words as follows.
#tbl(6,[*Word*],[#w("0010")],[#w("0011")],[#w("0100")],[#w("0101")],[#w("0110")],[$H$],[$-2$],[$-3$],[$-8$],[$-8$],[$-6$],table.hline(stroke:0.35pt+soft),[*Word*],[#w("1001")],[#w("1010")],[#w("1011")],[#w("1100")],[#w("1101")],[$H$],[$-2$],[$-7$],[$-6$],[$0$],[$0$])
For each admissible five-bit word, direct substitution gives the identity
#math.equation(block: true, numbering: "(1)", $ abs(f_0-f_3) = -6(e_0-r_0)+4(e_0 e_2-r_0 r_2)+H(u)-H(v). $)
For a short check on all entries, the value of each side is one on the words #w("00110"), #w("01010"), #w("10011"), #w("10100"), #w("10101") and #w("11010"). Both sides vanish on the ten other admissible words. Summing (3) over a cyclic word, the first difference sums to zero by $|E|=|R|$, the second by $P_2(E)=P_2(R)$, and the potential terms telescope. Each absolute value on the left must vanish. The fall indicator thus satisfies $f_i=f_(i+3)$ everywhere. With density one third it occupies exactly one residue class modulo three. This proves Lemma 2 again.

#pagebreak()
= 5. Finite verification and reproducibility

The supplement checks equations (1) and (3) and simulates small rings one site at a time. A second program computes the result of a complete sweep for every starting configuration in the table. The column labeled phase $j$ counts the starts that reach the pattern with ones at precisely the sites congruent to $j$ modulo three. The last column gives the maximum, over all starts, of the number of complete sweeps needed to first reach a fixed point.

#tbl(6,[$n$],[*Starts*],[*Phase 0*],[*Phase 1*],[*Phase 2*],[*Max. sweeps*],table.hline(stroke:0.35pt+soft),
[3],[8],[3],[2],[3],[2],[6],[64],[22],[21],[21],[4],[9],[512],[171],[171],[170],[4],[12],[4,096],[1,365],[1,366],[1,365],[5],[15],[32,768],[10,922],[10,923],[10,923],[6],[18],[262,144],[87,381],[87,381],[87,382],[6],[21],[2,097,152],[699,051],[699,050],[699,051],[6])

All 2,396,744 starts in the table reached one of the three phases. A third program works backward from the fixed points using binary decision diagrams. It reproduces all seven rows and gives an exact maximum of six sweeps for each of the two larger rings tested, $n=24$ and $n=27$. The proof in Sections 2 and 3 establishes eventual convergence for every $n=3m$. The numerical maxima apply to the sizes checked. The supplement includes all three programs and their expected output.

*Research methods.* ChatGPT 6.2 Astra developed the moving-word argument and wrote the verification programs. The supplement gives the exact inputs, source code and expected counts for repeating the calculations. GPT-6.2 Sol and Claude Fable 5.2 each reproduced the seven table rows using separate code.

= Discovery credit and declaration of AI assistance

Anthony DeMarco created the search program MEEP with Gemini as his sole collaborator in its creation. MEEP discovered the 16-cell HighLife memory that motivated this work. ChatGPT 6.2 Astra, Claude Fable 5.2 and Gemini 4 Neon helped develop and write the earlier memory study. DeMarco directed the follow-up investigation, read the manuscript and requested separate checks of the proof and the computations. Astra drafted this paper and performed an additional author-side verification. GPT-6.2 Sol, Claude Fable 5.2 and Gemini 4 Neon reviewed the manuscript internally.

= References

#text(size:10.5pt)[
[1] I. Donoso-Leiva, E. Goles, M. Ríos-Wilson and S. Sené. On the convergence of elementary cellular automata under sequential update modes. _Theoretical Computer Science_ *1086* (2026), 116250. #link("https://doi.org/10.1016/j.tcs.2026.116250")[doi:10.1016/j.tcs.2026.116250]. #link("https://arxiv.org/html/2509.07797v2")[arXiv:2509.07797v2, §3.2.2, Conjecture 1].

[2] M. Macauley, J. McCammond and H. S. Mortveit. Order independence in asynchronous cellular automata. #link("https://www.oldcitypublishing.com/journals/jca-home/jca-issue-contents/jca-volume-3-number-1-2008/jca-3-1-p-37-56/")[_Journal of Cellular Automata_ *3*(1) (2008), 37–56]. #link("https://arxiv.org/abs/0707.2360")[arXiv:0707.2360].

[3] B. Sethi, S. Roy and S. Das. Convergence of asynchronous cellular automata: Does size matter? #link("https://www.oldcitypublishing.com/journals/jca-home/jca-issue-contents/jca-volume-13-number-5-6-2018/jca-13-5-6-p-527-542/")[_Journal of Cellular Automata_ *13*(5–6) (2018), 527–542].
]
