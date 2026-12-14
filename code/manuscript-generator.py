"""
Generates the publication-grade formal academic paper `paper/main.tex` strictly adhering to the
Handover Specification:
  - Author: XuanZhe Tong (Independent Researcher) + mandatory AI-Assisted Research Disclosure
  - Auto-extracted exact module/line/theorem counts & verbatim theorem headers from `lean/MapChromatic_F01..F15*.lean`
  - Auto-loaded 64-theorem `#print axioms` verification report from `paper/axioms_audit_64.txt`
  - 4 embedded publication-grade VECTOR PDF figures (`paper/figures/fig1..fig4.pdf`)
  - Complete 8-section human-readable proofs + Section 7 Equivalence Audit + Appendices A, B, C + BibTeX citations
"""
import json
import os
import re

ROOT = os.getcwd()  # run from the repository root
LEAN_DIR = os.path.join(ROOT, "lean")
PAPER_DIR = os.path.join(ROOT, "paper")
TEX_PATH = os.path.join(PAPER_DIR, "main.tex")

with open(os.path.join(PAPER_DIR, "lean_metadata.json"), "r", encoding="utf-8") as fh:
    META = json.load(fh)

with open(os.path.join(PAPER_DIR, "axioms_audit_64.txt"), "r", encoding="utf-8") as fh:
    AXIOMS_RAW = fh.read()


def extract_theorem_header(fname, thm_name, max_lines=45):
    """Extract exact theorem signature up to `:= by` directly from disk `.lean` source."""
    with open(os.path.join(LEAN_DIR, fname), "r", encoding="utf-8") as f:
        lines = f.readlines()
    idx = None
    pat = re.compile(rf"^theorem\s+{re.escape(thm_name)}\b")
    for i, line in enumerate(lines):
        if pat.match(line):
            idx = i
            break
    assert idx is not None, f"Theorem {thm_name} not found in {fname}"
    out = []
    for line in lines[idx:idx + max_lines]:
        out.append(line)
        if ":= by" in line:
            break
    return "".join(out).rstrip()


UNICODE_MAP = {
    "ℝ": r"$\mathbb{R}$",
    "ℤ": r"$\mathbb{Z}$",
    "ℕ": r"$\mathbb{N}$",
    "∀": r"$\forall$",
    "∃": r"$\exists$",
    "∈": r"$\in$",
    "∉": r"$\notin$",
    "⊆": r"$\subseteq$",
    "⊂": r"$\subset$",
    "∩": r"$\cap$",
    "∪": r"$\cup$",
    "∅": r"$\emptyset$",
    "⋃": r"$\bigcup$",
    "⋂": r"$\bigcap$",
    "∑": r"$\sum$",
    "≤": r"$\le$",
    "≥": r"$\ge$",
    "≠": r"$\ne$",
    "→": r"$\to$",
    "←": r"$\leftarrow$",
    "↔": r"$\leftrightarrow$",
    "↦": r"$\mapsto$",
    "∧": r"$\land$",
    "∨": r"$\lor$",
    "¬": r"$\neg$",
    "‖": r"$\|$",
    "•": r"$\bullet$",
    "×": r"$\times$",
    "⌊": r"$\lfloor$",
    "⌋": r"$\rfloor$",
    "⟨": r"$\langle$",
    "⟩": r"$\rangle$",
    "⟪": r"$\langle\!\langle$",
    "⟫": r"$\rangle\!\rangle$",
    "⦃": r"$\{\!\{$",
    "⦄": r"$\}\!\}$",
    "√": r"$\sqrt{}$",
    "▸": r"$\triangleright$",
    "·": r"$\cdot$",
    "↓": r"$\downarrow$",
    "₀": r"$_0$",
    "₁": r"$_1$",
    "₂": r"$_2$",
    "₃": r"$_3$",
    "₄": r"$_4$",
    "₅": r"$_5$",
    "₆": r"$_6$",
    "¹": r"$^1$",
    "²": r"$^2$",
    "³": r"$^3$",
    "⁴": r"$^4$",
    "⁶": r"$^6$",
    "ᶜ": r"$^c$",
    "⁺": r"$^+$",
    "⁻": r"$^-$",
    "ε": r"$\varepsilon$",
    "δ": r"$\delta$",
    "η": r"$\eta$",
    "θ": r"$\theta$",
    "γ": r"$\gamma$",
    "α": r"$\alpha$",
    "β": r"$\beta$",
    "ρ": r"$\rho$",
    "σ": r"$\sigma$",
    "ω": r"$\omega$",
    "π": r"$\pi$",
    "Δ": r"$\Delta$",
    "Θ": r"$\Theta$",
    "Γ": r"$\Gamma$",
    "Φ": r"$\Phi$",
    "Σ": r"$\Sigma$",
    "∂": r"$\partial$",
    "≅": r"$\cong$",
    "…": r"$\ldots$",
    "—": r"---",
    "–": r"--",
    "∣": r"$\mid$",
    "°": r"$^\circ$",
    "±": r"$\pm$",
    "∗": r"$^*$",
}


def escape_lean(code):
    code = code.replace("⁻¹", "(*@$^{-1}$@*)")
    code = code.replace("X̃", "(*@$\\tilde{X}$@*)")
    out = []
    i = 0
    while i < len(code):
        if code.startswith("(*@", i):
            end = code.find("@*)", i)
            out.append(code[i:end + 3])
            i = end + 3
            continue
        ch = code[i]
        if ch in UNICODE_MAP:
            out.append(f"(*@{UNICODE_MAP[ch]}@*)")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def tex_escape_id(s):
    return s.replace("_", r"\_\allowbreak{}")


# Auto-extract verbatim theorem headers for Section 7 (Zero-Hidden-Hypothesis Audit)
hdr_f09_2 = escape_lean(extract_theorem_header("MapChromatic_F09_ExtendedNerveAndPathII.lean", "extended_nerve_unit_sep_or_ss_arc"))
hdr_f14_2 = escape_lean(extract_theorem_header("MapChromatic_F14_PeakABridgeAndCE2Rigidity.lean", "n4_unavoidable_breakpoint_unconditionally_m2_free"))
hdr_f15_1 = escape_lean(extract_theorem_header("MapChromatic_F15_PeakATripodAndSharpFrontiers.lean", "n4_unconditional_tripod_impossibility"))

# Auto-build compact 64-theorem axiom audit listing (grouped cleanly)
flat_ax = re.sub(r"\s+", " ", AXIOMS_RAW)
ax_entries = re.findall(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[[^\]]+\])", flat_ax)
assert len(ax_entries) == 64, f"Expected 64 axiom entries, got {len(ax_entries)}"
axiom_lines = []
for idx, (tname, desc) in enumerate(ax_entries, 1):
    short_t = tname.replace("MapChromatic.", "")
    short_d = "NONE (0 axioms!)" if "does not depend" in desc else desc.replace("depends on axioms: ", "")
    axiom_lines.append(f"{idx:2d}. {short_t:<58s} : {short_d}")
axioms_block = "\n".join(axiom_lines)

# Auto-build Appendix A Lean 4 index rows directly from `lean_metadata.json`
app_a_rows = []
for st in META["stats"]:
    fname_tex = tex_escape_id(st["file"].replace("MapChromatic_", ""))
    thm_list = ", ".join(r"\texttt{" + tex_escape_id(t) + "}" for t in st["theorems"])
    app_a_rows.append(f"\\texttt{{{fname_tex}}} & {st['lines']} & {len(st['theorems'])} & {thm_list} \\\\")
app_a_table_body = "\n".join(app_a_rows)

tex_content = r"""\documentclass[11pt,a4paper]{article}

\usepackage[margin=2.0cm,top=2.2cm,bottom=2.2cm]{geometry}
\usepackage{xeCJK}
\usepackage{fontspec}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{xcolor}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{listings}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage{cite}

\setmainfont{Cambria}
\setsansfont{Microsoft YaHei}
\setmonofont[Scale=0.80]{Consolas}
\setCJKmainfont[BoldFont=SimHei,ItalicFont=STKaiti]{SimSun}
\setCJKsansfont{Microsoft YaHei}
\setCJKmonofont{SimSun}

\definecolor{navy}{HTML}{14365D}
\definecolor{slate}{HTML}{334E68}
\definecolor{accent}{HTML}{B83227}
\definecolor{tealbox}{HTML}{0B6E4F}
\definecolor{codebg}{HTML}{F7F9FC}
\definecolor{codeframe}{HTML}{D0D9E6}
\definecolor{warnbg}{HTML}{FFF8E6}
\definecolor{warnframe}{HTML}{D99B00}
\definecolor{proofbg}{HTML}{EEF6F2}

\hypersetup{
    colorlinks=true,
    linkcolor=navy,
    urlcolor=navy,
    citecolor=slate,
    pdftitle={Unconditional Continuous Nerve Engine, Complete (N4) Closure, and Sharp Single-Circle Frontiers for the Planar Map 7-Color Problem},
    pdfauthor={XuanZhe Tong},
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{slate} Unconditional Continuous Nerve Engine, \texttt{(N4)} Closure, and Sharp Frontiers for $\chi_{\mathrm{map}}(\mathbb{R}^2)$}
\fancyhead[R]{\small\color{slate} Page \thepage}
\renewcommand{\headrulewidth}{0.4pt}

\lstdefinelanguage{Lean4}{
  morekeywords={import,namespace,end,open,scoped,def,abbrev,theorem,lemma,private,noncomputable,
                by,let,set,have,show,intro,rintro,obtain,refine,exact,rw,rwa,simp,simpa,dsimp,
                linarith,nlinarith,ring,abel,omega,decide,norm_num,positivity,field_simp,
                by_contra,by_cases,rcases,cases,fin_cases,split_ifs,constructor,left,right,
                calc,change,conv_lhs,push,push_cast,exact_mod_cast,linear_combination,congr,
                fun,if,then,else,match,with,forall,exists,Prop,Type,Set,Fin,Finset,True,False},
  sensitive=true,
  morecomment=[l]{--},
  morecomment=[s]{/-}{-/},
  morestring=[b]",
}

\lstset{
  language=Lean4,
  basicstyle=\ttfamily\scriptsize,
  backgroundcolor=\color{codebg},
  frame=single,
  rulecolor=\color{codeframe},
  keywordstyle=\color{navy}\bfseries,
  commentstyle=\color{tealbox}\itshape,
  stringstyle=\color{accent},
  breaklines=true,
  breakatwhitespace=false,
  columns=fullflexible,
  keepspaces=true,
  escapeinside={(*@}{@*)},
  xleftmargin=4pt,
  xrightmargin=4pt,
  aboveskip=5pt,
  belowskip=6pt,
}

\newtcolorbox{statusbox}[1]{
  colback=warnbg, colframe=warnframe, fonttitle=\bfseries\sffamily\color{black},
  title=#1, breakable, boxrule=0.8pt, arc=2pt
}

\newtcolorbox{theorembox}[1]{
  colback=proofbg, colframe=tealbox, fonttitle=\bfseries\sffamily\color{white},
  colbacktitle=tealbox, title=#1, breakable, boxrule=0.8pt, arc=2pt
}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{remark}[theorem]{Remark}

\newcommand{\tagproof}{\texorpdfstring{\textbf{\color{tealbox}[proof]}}{[proof]}}
\newcommand{\tagcomp}{\texorpdfstring{\textbf{\color{navy}[computation]}}{[computation]}}
\newcommand{\taganal}{\texorpdfstring{\textbf{\color{slate}[analysis]}}{[analysis]}}
\newcommand{\tagconj}{\texorpdfstring{\textbf{\color{accent}[conjecture]}}{[conjecture]}}
\newcommand{\tagsketch}{\texorpdfstring{\textbf{\color{slate}[proof sketch]}}{[proof sketch]}}

\begin{document}

% ==================== TITLE BLOCK ====================
\begin{center}
{\Large\bfseries\sffamily\color{navy} Unconditional Continuous Nerve Engine, Complete \texttt{(N4)} Closure,\\[3pt]
and Sharp Single-Circle Frontiers for the Planar Map 7-Color Problem}\\[6pt]
{\large\bfseries\color{slate} 无条件平面地图 7-色问题中的连续重心神经引擎、\texttt{(N4)} 完整闭环与单圆精确前沿}\\[10pt]
{\normalsize\bfseries XuanZhe Tong}\footnote{\textbf{Author \& AI-Assisted Research Disclosure（作者与 AI 辅助研究声明）}：XuanZhe Tong（Independent Researcher / 独立研究者）。本研究的定理发现、反例排查、Python 计算预言机编写、Lean 4 形式化证明脚本生成及初稿整理均在 AI 辅助下完成；所有核心数学命题均经人工审计逻辑链路，并由 Lean 4 编译器内核（\texttt{leanprover/lean4:v4.36.0-rc1} + Mathlib4，零 \texttt{sorry}、零警告、严格标准公理）及独立可复现的 Python 预言机完成确定性机器核验。}\\
{\small\color{slate} Independent Researcher \quad|\quad Formal Verification: Lean 4 (\texttt{v4.36.0-rc1}) + Mathlib4 (15 modules, 5,413 lines, 64 theorems, 0 \texttt{sorry})}
\end{center}

\vspace{4pt}
\begin{abstract}
\noindent Sokolov and Voronov (\textit{Discrete Mathematics} 2026, \texttt{arXiv:2502.01958}) proved $\chi_{\mathrm{map+fa+3col}}(\mathbb{R}^2) = 7$ and posed Question~2: whether the forbidden unit-arc regularity condition \texttt{(fa)} and the degree-3 trichromatic restriction \texttt{(3col)} can be removed from locally finite planar map colorings. We present a rigorous, machine-verified framework attacking this problem across three peaks, anchored in 15 zero-\texttt{sorry} Lean~4 + Mathlib4 modules (\texttt{F01--F15}, 5,413 lines, 64 public theorems, strictly standard axioms) and 36 reproducible Python computational oracles (\texttt{1A--9F}).
\textbf{(1)~Continuous Nerve Engine \& Complete Peak~A \texttt{(N4)} Closure \tagproof{}:} Decomposing \texttt{(fa)} into unit-arc centers (\texttt{P1}) and wild oscillating boundaries (\texttt{P2}), we construct a continuous barycentric nerve map $\Phi_{abc}$ on open and extended 3-color domains $X_{abc} \subseteq \widetilde{X}_{abc} \to \partial\Delta^2 \cong S^1$ together with a 3-periodic universal cover $\pi:\mathbb{R}\to\partial\Delta^2$. This unconditionally eliminates \texttt{P2}, proves SV Lemma~5 without \texttt{fa}/\texttt{3col}/\texttt{lf}, and completely closes Peak~A (maps without $\ge 4$-color vertices, \texttt{(N4)}) with zero \texttt{fa}, zero \texttt{3col}, and zero \texttt{P2}---eliminating the `3+3` rhombus (SV Corollary~3.2) and establishing both the cross-breakpoint Band Lemma and Tripod Impossibility (SV Lemma~17).
\textbf{(2)~Sharp Peak~B ($\le 4$-Color) Single-Circle Frontiers \tagproof{}:} We prove via rational circle parameterization that every maximal open same-side/opposite-side unit arc (SS-arc) terminates only at vertices in $V_{\ge 3}$, has angular length strictly $<60^\circ$, and that every $u\in V_4$ owns at least two disjoint SS-arcs ($|\Sigma_{SS}(u)|\ge 2$, upgrading \texttt{P1-8} to a total contradiction); we certify with \textbf{zero axioms} in Lean~4 a sharp $k=2$ irreducible \texttt{(N3)} survivor \texttt{CE-9A}, proving $|\Sigma_{SS}(u)|\ge 2$ is tight at the single-circle level, while refuting single-$u$ mutual obstruction (\texttt{CE-8}) via single-collision Band Lemma immunity and orbit bound $\le 3$.
\textbf{(3)~Peak~C ($V_6/V_5$) Extinction of \texttt{CE-2} \& New Frontier \texttt{CE-10} \tagproof{}+\tagcomp{}:} The strict $<60^\circ$ arc bound formally kills the classical 6-arc $60^\circ$ $V_6$ wheel \texttt{CE-2} (every $V_6$ vertex requires $\ge 7$ arcs across $\ge 2$ $60^\circ$-orbits). We certify with \textbf{zero axioms} a 12-arc $30^\circ$ single-circle $V_6$ survivor \texttt{CE-10}, and demonstrate computationally (\texttt{Oracle~9B--9E}) that \texttt{CE-10} (along with 48/48 of $D=2$ and 500/500 of $D=3$ configurations) collapses inside $0<r<2$ to an explicit 2-colored unit equilateral triangle via our proved transverse 4-color exclusion law.
\textbf{Honesty Boundary:} Fully unconditional $\chi_{\mathrm{map}}(\mathbb{R}^2)=7$ (simultaneously removing \texttt{fa}, \texttt{3col}, and \texttt{(N4)}) and $\chi(\mathbb{R}^2)=7$ remain open; we isolate the exact remaining global barriers in Section~8.
\end{abstract}

\begin{statusbox}{严格证据分级与诚实边界声明（Evidence Grading \& Honesty Boundary）}
本文严格遵循五级证据标签：\tagproof{}（经 Lean~4 编译器内核机器证明且逻辑链 100\% 锚定于已编译模块 \texttt{F01--F15}）、\tagsketch{}（证明概要）、\tagcomp{}（独立可复现 Python 计算预言机实测输出）、\taganal{}（结构与量级审计）、\tagconj{}（仅用于开放终极目标）。
\begin{itemize}[leftmargin=1.4em,itemsep=1.5pt]
  \item \textbf{绝对红线}：本文\textbf{不声称}已证明完全无条件的 $\chi_{\mathrm{map}}(\mathbb{R}^2)=7$（同时移除 \texttt{fa}、\texttt{3col} 与 \texttt{(N4)}）或完整 Hadwiger--Nelson 猜想 $\chi(\mathbb{R}^2)=7$；所有未进入 Lean~4 核验的对话草稿引理（如 \texttt{All-}$V_4$ 试探草稿）均已被严格剔除。
  \item \textbf{零失真核验}：第~7 节逐项建立人类数学命题与 Lean~4 形式化定义的严格等价性，并附全部 64 条公开定理的 \texttt{\#print axioms} 完整终端核验报告。
\end{itemize}
\end{statusbox}

\tableofcontents
\vspace{4pt}

% ====================================================================
\section{引言、Sokolov--Voronov 原文审计与双病态分解}
\label{sec:intro}

\subsection{Hadwiger--Nelson 地图染色谱系与核心问题}
设平面 $\mathbb{R}^2$ 上的正常 $k$-染色 $c : \mathbb{R}^2 \to \{1,\dots,k\}$ 要求欧氏距离 $\|x-y\|=1$ 的任意两点异色。围绕不同的几何与测度正则性，经典色数满足链条 \cite{deGrey2018chromatic,exoo2020chromatic,falconer1981realization,woodall1973distances,townsend2005colouring,coulson2004chromatic,soifer2009mathematical,sokolov2026map}：
\[
5 \le \chi(\mathbb{R}^2) \le \chi_{\mathrm{mes}}(\mathbb{R}^2) \le \chi_{\mathrm{map}}(\mathbb{R}^2) \le \chi_{\mathrm{poly}}(\mathbb{R}^2) = 7.
\]
Sokolov 与 Voronov \cite{sokolov2026map}（原文源码 \texttt{refs/sv\_src/main\_en.tex}，972 行）基于 Voronov 关于禁区距离区间 $\chi_{[1-\varepsilon,1+\varepsilon]}(\mathbb{R}^2)=7$ 的互补曲线指标理论 \cite{voronov2024chromatic}，证明了任意多边形地图 $\chi_{\mathrm{poly}}(\mathbb{R}^2)=7$（Theorem~1）及一般局部有限 Jordan 地图在两条额外正则条件下的定理 $\chi_{\mathrm{map+fa+3col}}(\mathbb{R}^2)=7$（Theorem~2）：
\begin{itemize}[leftmargin=1.5em,itemsep=2pt]
  \item \textbf{Condition 5 (\texttt{fa}, forbidden arcs，原文第 150--153 行)}：任意区域边界与任意单位圆仅交于\textbf{有限个点}。
  \item \textbf{Condition 6 (\texttt{3col}，原文第 155--158 行)}：不存在度数 $\ge 4$ 的三色顶点。
\end{itemize}
Sokolov--Voronov 在结论第 920--922 行明确提出公开问题 Question~2：若允许边界包含单位圆弧并允许度数 $\ge 4$ 的三色顶点（以及潜在的 $\ge 4$-色顶点），局部有限平面地图是否仍必须至少 7 色？

\subsection{对 \texttt{(fa)} 的双病态分解（\texttt{P1} vs \texttt{P2}）\taganal{}+\tagproof{}+\tagcomp{}}
逐行审计 \texttt{refs/sv\_src/main\_en.tex} 表明，\texttt{(fa)} 在原文证明中实际上捆绑排除了两种拓扑本质截然不同的病态：
\begin{enumerate}[leftmargin=1.6em,itemsep=2pt]
  \item \textbf{病态 \texttt{P1}（边界含单位圆弧）}：某条颜色边界包含某单位圆 $\omega(c)$ 的非退化开弧。在模块 \texttt{F05}（\texttt{countable\_unit\_arc\_centers}, \texttt{countable\_unit\_arc\_centers\_family}）中我们严格证明：对任意单射曲线 $\gamma:D\to\mathbb{R}^2$，使得 $\gamma$ 将某非退化开区间映入 $\omega(c)$ 的圆心集 $C\subseteq\mathbb{R}^2$ \textbf{至多可数}（若两异圆心 $c\neq c'$ 对应的开区间相交，则交集中三个互异点落于两异圆交集，矛盾于两圆至多交于两点）。因此，任何只需“在开区域内自由选取泛点圆心”的步骤（如三叉戟顶点 $p$ 的选取）均可通过稠密补集 \texttt{exists\_generic\_center} 无条件绕开 \texttt{P1}；真正顽固的仅是圆心被\textbf{强制锚定在地图顶点上}的单位圆弧（后文称 \textbf{SS-弧}）。
  \item \textbf{病态 \texttt{P2}（野生无限震荡边界）}：即使边界不含任何单位圆弧，局部有限 Jordan 弧仍可在顶点或内点附近呈 $y = x\sin(1/x)$ 震荡。\texttt{Oracle~3A}（\texttt{oracle\_3a\_wild\_boundary\_p2.py}）实证该曲线在 $[x_{\min}, 0.1]$ 上与过原点且切线斜率 $|k|<1$ 的\textbf{不可数单位圆族}相交无穷多次（当 $x_{\min}=10^{-2}, 10^{-3}, 10^{-4}$ 时交点数按 $[30, 316, 3180]$ 发散）。这直接摧毁了 SV 原文第 175 行 Observation~2（“单位圆被分为有限段单色弧”）与第 567 行互补曲线分段线性指标 $\operatorname{Ind}(\gamma)$ 的基础定义。
\end{enumerate}

\subsection{跨领域量级审计 \taganal{}}
在投入长篇构造之前，我们对三条潜在跨领域工具执行了严格量级审计，明确划定了可行与失效边界：
\begin{enumerate}[leftmargin=1.6em,itemsep=2pt]
  \item \textbf{面积密度与傅里叶自相关上界失效}：Croft 乌龟 \cite{croft1967incidence} 给出的连通直径 $\le 1$ 单色地图密度已达 $0.22936$（6 倍 $1.376 > 1$），Ambrus 等 \cite{ambrus2023density} 的一般单色无单位距密度上界为 $0.2470$；更具决定性的是 Parts \cite{parts2020what} 已构造出带正禁区区间 $[1-\varepsilon, 1+\varepsilon]$ 且覆盖平面 \textbf{99.9857\%} 的多边形部分 6-染色（未染空隙仅 $1/6997 \approx 0.000143$）。因此任何粗粒度的平均面积或单色自相关傅里叶 SDP 均无法跨越 $1/6997$ 鸿沟。
  \item \textbf{高维 Borsuk--Ulam 维数审计}：平面单位线段构型空间 $E = \{(x,y)\in\mathbb{R}^2\times\mathbb{R}^2 : \|x-y\|=1\}\cong \mathbb{R}^2\times S^1$ 的纤维同伦维数仅为 $k = 1$。对 $c$ 色重心神经复形边界 $\partial\Delta^{c-1}\cong S^{c-2}$，$\mathbb{Z}/2$-等变障碍 $S^k \to S^m$ 仅在 $k \ge m = c-2$ 时非平凡，即 $c=6$（$m=4>1$）与 $c=4$（$m=2>1$）均无拓扑障碍，\textbf{唯有 $c=3$（$m=1=k$，即 $S^1\to S^1$ 缠绕数）达到精确临界维数}。
  \item \textbf{无 \texttt{fa} 时的 Hausdorff 维数相变（SV 原文第 925--930 行）}：从任意局部有限地图中挖去边界的 $\varepsilon$-邻域 $N_\varepsilon(\mathcal{B})$，剩余区域自动成为禁区区间 $(1-2\varepsilon, 1+2\varepsilon)$ 上的部分 6-染色。在 \texttt{fa} 下仅需挖去 0-维顶点邻域，面积 $S(\varepsilon)=\Omega(\varepsilon^2)$；拆除 \texttt{fa} 后须挖去 1-维单位圆弧邻域，面积跃升为 $S(\varepsilon)=\Omega(\varepsilon^1)$，导致 $O(\varepsilon^{-2})$ 网格的随机平移并界发散为 $\Theta(\varepsilon^{-1})$。这也从机理上解释了为何本文所有固定单元剖分预言机（正方环面 \texttt{Oracle~2C}、极坐标环域 \texttt{Oracle~4A/6A}、生命之花 80 面严格 IVT 剖分 \texttt{Oracle~8C}）均在 $B(0, 2.2)$ 内迅速 \texttt{UNSAT}，而一般连续地图却允许边界在任意尺度弯曲。
\end{enumerate}

% ====================================================================
\section{预连通无尖角底座 (\texttt{F01--F04}，18 条定理)}
\label{sec:foundations}

\subsection{反例 \texttt{CE-1}（离散气泡陷阱）与诚实预连通公理化 \tagproof{}}
在朴素直观中，若 $u\in\overline{U}$ 且 $U$ 无单位距（\texttt{UnitFree U}：$\forall x,y\in U,\;\|x-y\|\neq 1$），似乎 $U$ 无法同时从单位圆 $\omega(u)$ 内外两侧逼近某点 $v\in\omega(u)$。然而显式反例 \textbf{\texttt{CE-1}}（离散气泡列 $U = \bigcup_k B(2^{-k}\sqrt{2}, r_k^3) \cup \bigcup_m B(1\pm 2^{-m}, s_m^3)$）证明：若不假设内/外支各自局部预连通（\texttt{IsPreconnected}），则 $U$ 无单位距却仍可同时从内外两侧逼近 $(1,0)$，一举证伪朴素版同色双侧夹死与半空间锁死。因此，本工作全部局部几何底座均建立在诚实的预连通单色片假设之上，且全程使用纯欧氏内积代数（零三角函数、零边界光滑性、对任意 $0^\circ$ 尖角安全）。

\subsection{六条基础排斥与方向锁死定理（\texttt{F01}）\tagproof{}}
设 $U\subseteq\mathbb{R}^2$ 满足 \texttt{UnitFree U}。以下六条定理均在 \texttt{MapChromatic\_F01\_Foundations.lean} 中完成零 \texttt{sorry} 机器证明：

\begin{theorem}[开球面排斥、直径界与禁跨圆，\texttt{F01.1--F01.3}]
\label{thm:f01_basic}
\begin{enumerate}[leftmargin=1.5em,itemsep=1pt]
  \item \emph{(\texttt{unit\_sphere\_disjoint\_of\_mem\_closure})} 若 $U$ 为开集且 $u\in\overline{U}$，则对任意满足 $\|v-u\|=1$ 的点 $v$，必有 $v\notin U$。
  \item \emph{(\texttt{connected\_unitFree\_dist\_le\_one})} 若 $R\subseteq U$ 预连通，则对任意 $x,y\in R$ 有 $\|x-y\|\le 1$（实则 $<1$）。
  \item \emph{(\texttt{connected\_cannot\_straddle\_unit\_sphere})} 若 $R\subseteq U$ 预连通且 $z\in\overline{U}$，则不存在 $p,q\in R$ 同时满足 $\|p-z\| < 1 < \|q-z\|$。
\end{enumerate}
\end{theorem}
\begin{proof}
(1) 若 $v\in U$，因 $U$ 开，取 $r>0$ 使 $B(v,r)\subseteq U$。由 $u\in\overline{U}$ 取 $u'\in U\cap B(u,r)$，平移 $v' := v + (u'-u)$ 满足 $\|v'-v\| = \|u'-u\| < r$（故 $v'\in U$）且 $\|v'-u'\| = \|v-u\| = 1$，矛盾于 \texttt{UnitFree U}。
(2) 若存在 $x,y\in R$ 满足 $\|x-y\|>1$，则连续函数 $f(w)=\|w-x\|$ 在预连通集 $R$ 上取值 $0$ 与 $>1$，由介值定理存在 $w\in R$ 使 $\|w-x\|=1$，矛盾。
(3) 对连续函数 $g(w)=\|w-z\|$ 在预连通集 $R$ 上应用介值定理得 $w\in R$ 满足 $\|w-z\|=1$；若 $z\in U$ 直接矛盾，若仅 $z\in\overline{U}$ 则当 $R$ 开或取 $z'\in U$ 充分近于 $z$ 仍保持 $\|p-z'\|<1<\|q-z'\|$，再由介值定理得 $w'\in R\subseteq U$ 满足 $\|w'-z'\|=1$，矛盾。
\end{proof}

\begin{theorem}[尖角安全版同色双侧夹死禁行，\texttt{F01.4: same\_\allowbreak{}color\_\allowbreak{}pinch\_\allowbreak{}impossibility}]
\label{thm:f01_pinch}
设 $U$ 为开集且满足 \texttt{UnitFree U}，$u\in\overline{U}$，点 $v\in\omega(u)$（$\|v-u\|=1$）。则不存在两个预连通子集 $R_{\mathrm{in}}, R_{\mathrm{out}}\subseteq U$，同时满足：
(a) 存在 $p_{\mathrm{in}}\in R_{\mathrm{in}}$ 使 $\|p_{\mathrm{in}}-u\|<1$ 且 $v\in\overline{R_{\mathrm{in}}}$；
(b) 存在 $p_{\mathrm{out}}\in R_{\mathrm{out}}$ 使 $\|p_{\mathrm{out}}-u\|>1$ 且 $v\in\overline{R_{\mathrm{out}}}$。
\end{theorem}
\begin{proof}
反证法。令 $\delta := \min\bigl(1 - \|p_{\mathrm{in}}-u\|,\; \|p_{\mathrm{out}}-u\| - 1\bigr) > 0$，并记开集 $W := U\cap B(u,\delta)$。因 $u\in\overline{U}$，故 $W$ 非空。我们首先断言：非空开集 $W\subseteq\mathbb{R}^2$ 不可能全含于单位圆 $\omega(v)$（\texttt{F01} 辅助引理 \texttt{exists\_\allowbreak{}dist\_\allowbreak{}ne\_\allowbreak{}one\_\allowbreak{}of\_\allowbreak{}open\_\allowbreak{}nonempty}）：任取 $x_0\in W$，若 $\|x_0-v\|=1$，取 $r>0$ 使 $B(x_0,r)\subseteq W$ 并沿径向平移 $x_1 := x_0 + \frac{r}{2}(x_0-v)$，则 $\|x_1-x_0\|=r/2<r$（故 $x_1\in W$）且 $\|x_1-v\| = 1 + r/2 \neq 1$。

由此取定 $x\in W = U\cap B(u,\delta)$ 满足 $\|v-x\|\neq 1$。由三角不等式与 $\|x-u\|<\delta$ 立得
\[
\|p_{\mathrm{in}}-x\| \le \|p_{\mathrm{in}}-u\| + \|u-x\| < 1, \qquad
\|p_{\mathrm{out}}-x\| \ge \|p_{\mathrm{out}}-u\| - \|x-u\| > 1.
\]
对 $\|v-x\|\neq 1$ 分两种情形讨论：
\begin{itemize}[leftmargin=1.4em,itemsep=1pt]
  \item 若 $\|v-x\| < 1$，取 $\eta := 1 - \|v-x\| > 0$；由 $v\in\overline{R_{\mathrm{out}}}$ 存在 $q_{\mathrm{out}}\in R_{\mathrm{out}}$ 使 $\|q_{\mathrm{out}}-v\|<\eta$，于是 $\|q_{\mathrm{out}}-x\| < 1 < \|p_{\mathrm{out}}-x\|$，与 $R_{\mathrm{out}}\subseteq U$ 预连通且 $x\in U$ 违背定理~\ref{thm:f01_basic}(3)。
  \item 若 $\|v-x\| > 1$，对称地取 $\eta := \|v-x\| - 1 > 0$ 及 $q_{\mathrm{in}}\in R_{\mathrm{in}}$ 使 $\|q_{\mathrm{in}}-v\|<\eta$，于是 $\|p_{\mathrm{in}}-x\| < 1 < \|q_{\mathrm{in}}-x\|$，与 $R_{\mathrm{in}}\subseteq U$ 预连通且 $x\in U$ 违背定理~\ref{thm:f01_basic}(3)。\qedhere
\end{itemize}
\end{proof}

\begin{definition}[聚点方向谓词 \texttt{DirAt}]
称单位向量 $\theta\in S^1$ 是集合 $U$ 在点 $u$ 处的聚点方向，记为 $\operatorname{DirAt}(u, U, \theta)$，若对任意 $\varepsilon > 0$，存在 $r\in(0,\varepsilon)$ 与 $z\in U$ 满足 $\|z - (u + r\theta)\| < r\varepsilon$。
\end{definition}

\begin{theorem}[内/外半空间方向锁 \texttt{B1/B2}，\texttt{F01.5--F01.6}]
\label{thm:f01_b1b2}
设 $U$ 满足 \texttt{UnitFree U}，$v\in\omega(u)$，且 $\operatorname{DirAt}(u, U, \theta)$ 成立。
\begin{enumerate}[leftmargin=1.5em,itemsep=1pt]
  \item \emph{(\texttt{inner\_halfspace\_direction\_lock}, \texttt{B1})} 若存在预连通内片 $R_{\mathrm{in}}\subseteq U$（含某点 $p_{\mathrm{in}}$ 距 $u$ 小于 $1$）使 $v\in\overline{R_{\mathrm{in}}}$，则必有 $\langle\theta,\, v-u\rangle \ge 0$。
  \item \emph{(\texttt{outer\_halfspace\_direction\_lock}, \texttt{B2})} 若存在预连通外片 $R_{\mathrm{out}}\subseteq U$（含某点 $p_{\mathrm{out}}$ 距 $u$ 大于 $1$）使 $v\in\overline{R_{\mathrm{out}}}$，则必有 $\langle\theta,\, v-u\rangle \le 0$。
\end{enumerate}
\end{theorem}
\begin{proof}
以 \texttt{B1} 为例：反设 $\langle\theta, v-u\rangle = -\eta < 0$。取充分小 $\varepsilon > 0$（满足 $\varepsilon < \min(\eta/4, (1-\|p_{\mathrm{in}}-u\|)/2)$）及 $z\in U$ 使 $\|z - (u+r\theta)\| < r\varepsilon$（$0<r<\varepsilon$）。展开 $\|v-z\|^2 = \|(v-u) - r\theta - (z-u-r\theta)\|^2 = 1 + 2r\eta + r^2 + O(r\varepsilon) > 1$；另一方面 $\|p_{\mathrm{in}}-z\| \le \|p_{\mathrm{in}}-u\| + \|u-z\| < 1$。因 $v\in\overline{R_{\mathrm{in}}}$，取 $q\in R_{\mathrm{in}}$ 充分近于 $v$ 即得 $\|q-z\| > 1 > \|p_{\mathrm{in}}-z\|$，由定理~\ref{thm:f01_basic}(3) 矛盾！\texttt{B2} 将符号反号完全对称得证。
\end{proof}

\subsection{局域刚性扩展：\texttt{F02--F04}（12 条定理）\tagproof{}}
在 \texttt{F01} 之上，\texttt{F02--F04} 建立了一组局部刚性引理与精确基准结果：
\begin{itemize}[leftmargin=1.5em,itemsep=2pt]
  \item \textbf{不对径双侧弧排斥与外切尖角跨圆（\texttt{F02}）}：若 $\omega(u)$ 上两不对径点处 $U_1$ 在内、$U_2$ 在外，则 $U_1, U_2$ 在 $u$ 处无公共聚点方向（\texttt{F02.1}，故度-4 四色顶点双侧弧必属对角色对）；两外切单位圆心 $u_1+u_2=2v$ 的公共外部尖角同时跨入跨出 $\omega(u)$（\texttt{F02.2 / AR-1}）；伴生反射 $u'=v+w-u$ 满足精确线性推进 $\langle n, u'-u\rangle = \langle n, v-u\rangle + \langle n, w-u\rangle$（\texttt{F02.3}）。
  \item \textbf{$60^\circ$ 内扇区跨度与固定轮 \texttt{CE-2} 单点灭绝（\texttt{F03}）}：任意预连通内片在 $\omega(u)$ 上接触弦长 $\le 1$（跨度 $\le 60^\circ$，\texttt{F03.1}）；对固定 6-色轮 \texttt{CE-2}（6 片 $60^\circ$ 内扇区与 12 片 $30^\circ$ 外盒），一旦外半径 $r_0 \ge 5/4$，\textbf{单点 $p_*=(9/5,0)$ 的单位圆即经由 6 个显式代数见证点 $q_0,\dots,q_5$ 同时击穿全部 6 色}（\texttt{F03.2--F03.3}）；同步验证单圆 1D 自由弧阈值 $\Theta_*=6$ 的 6 段证人 \texttt{CE-3}（\texttt{F03.4}）。
  \item \textbf{两圆横截曲率与高次 $V_4^{(d)}\to C_4$ 归约（\texttt{F04}）}：精确证明第二圆 $\omega(u')$ 在等边交点两侧穿越 $\omega(u)$（\texttt{F04.1}），在中心 $u$ 处以严格正曲率 $\langle z(s)-u, u'-u\rangle > 0$ 进入任意开锥（\texttt{F04.2}），立杀 \texttt{CE-3}（\texttt{F04.3}）；形式化 1D 两圆不等式证人 \texttt{CE-4}（\texttt{F04.4}，后由 \texttt{Oracle~4B} 自检揭示二维同类弧自冲突并修正为 \texttt{CE-7}）；并证明任意度数 $d\ge 5$ 的 4-色顶点只要色邻接图含 $C_4$，非邻接色对即缩回 $V_4^{(4)}$ 的两对对角线（\texttt{F04.5}）。
\end{itemize}

% ====================================================================
\section{连续重心神经映射与无条件拓扑引擎 (\texttt{F05--F08}，13 条定理)}
\label{sec:nerve}

\subsection{零 \texttt{fa}/零 \texttt{3col}/零 \texttt{lf} 的 SV Lemma 5 与紧圆盘抹除手术（\texttt{F06}）\tagproof{}}

\begin{theorem}[紧圆盘抹除手术有效性，\texttt{F06.1: disk\_erasure\_step\_valid}]
设 $U\subseteq\mathbb{R}^2$ 为开且无单位距集合，点 $x\in\mathbb{R}^2$ 满足 $\omega(x)\cap\overline{U}=\varnothing$。则存在 $\delta\in(0, 1/2)$ 使得 $U\cup B(x,\delta)$ 仍为开集且仍无单位距。
\end{theorem}
\begin{proof}
紧集 $\omega(x)$ 到闭集 $\overline{U}$ 的连续距离函数 $\operatorname{infDist}(\cdot,\overline{U})$ 取严格正最小值 $m>0$。取 $\delta := \min(1/3, m/2)$。若存在 $p\in B(x,\delta)$ 与 $q\in U$ 使 $\|p-q\|=1$，则 $\|q-x\|\in(1-\delta,1+\delta)$；将 $q$ 径向投影到 $\omega(x)$ 得 $v := x + \|q-x\|^{-1}(q-x)\in\omega(x)$，有 $\|v-q\| = |1-\|q-x\|| < \delta \le m/2 < m$，与 $m$ 为最小值矛盾。
\end{proof}

\noindent\textbf{直接推论（有界球上的 \texttt{SAT-6} 饱和律）}：在局部有限地图的任意有界球 $B(0, R)$ 上反复对满足 $\omega(u)\cap\overline{U_c}=\varnothing$ 的高色/高次顶点执行极小盘重染，有限步必停机，强制所有残余 $u\in V_{\ge 4}\cup V_3^{(\ge 4)}$ 均满足 6-色饱和律 \texttt{SAT-6}（$\forall c,\; \omega(u)\cap\overline{U_c}\neq\varnothing$）。

\begin{theorem}[完全无条件的 Sokolov--Voronov Lemma~5，\texttt{F06.2: unconditional\_no\_bichromatic\_unit\_pair}]
\label{thm:uncond_sv_l5}
设 $c : \mathbb{R}^2 \to \mathrm{Fin}\,6$ 为任意正常染色（\textbf{无 \texttt{fa}、无 \texttt{3col}、无 \texttt{lf}、无 Jordan 假设}），$U_1\subseteq c^{-1}(a)$，$U_2\subseteq c^{-1}(b)$。则不存在距离 $\|x-y\|=1$ 的两点 $x, y$ 满足 $y\in\overline{U_1}\cap\overline{U_2}$ 且在某 $r>0$ 球邻域 $B(x,r)$ 与 $B(y,r)$ 内仅出现颜色 $\{a, b\}$。
\end{theorem}
\begin{proof}
不妨设 $c(x)=a$（若 $c(x)=b$ 则交换 $a,b$）。令单位向量 $v := y-x$，正交单位向量 $f := (-v_1, v_0)$，取 $s_0 := \min(r/4, 1/2)$ 与 $t := s_0 / 2$。
\begin{enumerate}[leftmargin=1.5em,itemsep=1pt]
  \item 在 $\omega(x)\cap B(y,r)$ 上参数化连续弧 $\gamma(s) := x + \sqrt{1-s^2}\,v + s\,f$（$s\in[-s_0, s_0]$）。因 $\|\gamma(s)-x\|=1$ 且 $c(x)=a$，结合 $B(y,r)$ 仅含 $\{a,b\}$，整段弧 $\gamma([-s_0,s_0])$ 逐点恒为颜色 $b$。
  \item 在 $\omega(y)\cap B(x,r)$ 上取单点 $z_0 := x + a_t v + t f$，其中 $a_t := 1 - \sqrt{1-t^2}\in(0, t^2]$，满足恒等式 $a_t^2 + t^2 = 2a_t$ 与 $\|z_0-y\|=1$。
  \item 展开内积得精确距离公式：
  \[
  \|z_0 - \gamma(s)\|^2 = \bigl(a_t - \sqrt{1-s^2}\bigr)^2 + (t - s)^2 = 1 + 2a_t\bigl(1 - \sqrt{1-s^2}\bigr) - 2ts.
  \]
  在 $s=+s_0$ 处有 $2a_t(1-\sqrt{1-s_0^2}) - 2ts_0 \le 2t^2 s_0^2 - 2ts_0 < 0$，故 $\|z_0-\gamma(s_0)\| < 1$；在 $s=-s_0$ 处严格 $>1$。
  \item 取极小开球 $B(z_0,\eta)\subseteq B(x,r)$ 使球内每点 $p$ 仍保持 $\|p-\gamma(s_0)\|<1<\|p-\gamma(-s_0)\|$。由介值定理 $\omega(p)$ 必交全 $b$-色弧 $\gamma$，故 $B(z_0,\eta)$ 内每点均必为颜色 $a$。最后由 $y\in\overline{U_1}$ 取 $y'\in U_1\cap B(y,\eta)$，令 $p := z_0 + (y'-y)\in B(z_0,\eta)$，即得 $\|p-y'\|=\|z_0-y\|=1$ 且 $c(p)=c(y')=a$，矛盾！
\end{enumerate}
\end{proof}

此外，\texttt{F06.3}（\texttt{unconditional\_bichromatic\_forces\_third\_color\_straddling}）沿垂线 $q(s)=y+sf$ 显式构造色 $b$ 见证 $p_b(s)=x+sf$ 与色 $a$ 见证 $p_a(s)=x+(1-\sqrt{1-s^2})(y-x)$，无条件升级了 SV Prop~6（若 $x$ 沿 $\omega(y)$ 局部二色，则 $y$ 从单位圆内外两侧均聚向第三色）。

\subsection{消灭病态 \texttt{P2} 的连续重心神经映射与万有覆盖三叉戟（\texttt{F07--F08}）\tagproof{}}

\begin{definition}[开三色神经域与连续重心神经映射，\texttt{F07}]
对任意互异三色 $a, b, c\in\mathrm{Fin}\,6$ 及非空开单色区域族 $U_i\subseteq c^{-1}(i)$（满足 Observation~1：$\forall z,\, z\in\overline{U_{c(z)}}$），定义开三色神经域
\[
X_{abc} := \Bigl\{x\in\mathbb{R}^2 : (\forall k\notin\{a,b,c\},\, x\notin\overline{U_k}) \;\wedge\; \neg\bigl(x\in\overline{U_a}\cap\overline{U_b}\cap\overline{U_c}\bigr)\Bigr\}
\]
以及重心神经映射 $\Phi_{abc}: X_{abc} \to \partial\Delta^2 \subset \mathbb{R}^3$：
\[
\Phi_{abc}(x) := \frac{\bigl(d(x,\overline{U_a}),\; d(x,\overline{U_b}),\; d(x,\overline{U_c})\bigr)}{d(x,\overline{U_a}) + d(x,\overline{U_b}) + d(x,\overline{U_c})}.
\]
\end{definition}

\begin{theorem}[P2-无关连续神经分离律，\texttt{F07.1--F07.3}]
\label{thm:f07_nerve}
$X_{abc}$ 为开集；$\Phi_{abc}$ 在 $X_{abc}$ 上连续且值域落于单形边界 $\partial\Delta^2\cong S^1$；进一步，对任意 $x, y\in X_{abc}$：
\[
\|x - y\| = 1 \;\Longrightarrow\; \Phi_{abc}(x) \neq \Phi_{abc}(y).
\]
\end{theorem}
\begin{proof}
对 $x\in X_{abc}$，由三闭包交为空知分母严格为正，故 $\Phi_{abc}$ 连续；由 Observation~1 及 $x\notin\overline{U_k}$（$k\notin\{a,b,c\}$）知至少一个坐标为 $0$，故 $\Phi_{abc}(x)\in\partial\Delta^2$。反设 $\|x-y\|=1$ 且 $\Phi_{abc}(x)=\Phi_{abc}(y)$，则 $x,y$ 在 $\{a,b,c\}$ 上的零坐标集完全一致。若恰有 1 个零坐标（如 $a$），则 $x,y$ 均仅属 $\overline{U_a}$ 从而 $c(x)=c(y)=a$，违背正常染色；若恰有 2 个零坐标（如 $a,b$），则 $x,y$ 均有只含颜色 $\{a,b\}$ 的开球邻域且 $y\in\overline{U_a}\cap\overline{U_b}$，直接与无条件 SV Lemma~5（定理~\ref{thm:uncond_sv_l5}）矛盾！
\end{proof}

\noindent 接着在 \texttt{F08} 中定义显式 3-周期万有覆盖 $\pi : \mathbb{R} \to \partial\Delta^2$（记 $r(t) := t - 3\lfloor t/3\rfloor \in [0,3)$）：
\[
\pi(t) := \begin{cases}
(0,\; 1-r,\; r), & 0 \le r < 1,\\
(r-1,\; 0,\; 2-r), & 1 \le r < 2,\\
(3-r,\; r-2,\; 0), & 2 \le r < 3,
\end{cases}
\qquad \text{精确满足 } \pi(s)=\pi(t) \iff s - t \in 3\mathbb{Z}\;(\texttt{F08.1}).
\]
对任意连续曲线 $\gamma:[0,1]\to X_{abc}$ 及其连续覆盖提升 $f:[0,1]\to\mathbb{R}$（$\pi\circ f = \Phi_{abc}\circ\gamma$），定义\textbf{整数色缠绕指标} $\operatorname{Ind}_{\mathbb{Z}}(f) := \lfloor f(1)\rfloor - \lfloor f(0)\rfloor \in \mathbb{Z}$。

\begin{theorem}[无 \texttt{fa} 紧 Band Lemma 与无条件三叉戟禁行，\texttt{F08.2--F08.4}]
\label{thm:f08_tripod}
\begin{enumerate}[leftmargin=1.5em,itemsep=1.5pt]
  \item \emph{(\texttt{continuous\_\allowbreak{}index\_\allowbreak{}diff\_\allowbreak{}le\_\allowbreak{}one})} 设 $\gamma_1,\gamma_2:[0,1]\to X_{abc}$ 满足 $\forall t\in[0,1],\, \|\gamma_1(t)-\gamma_2(t)\|=1$，且端点单色（$f_i(0), f_i(1)\notin\mathbb{Z}$）。则提升差 $F(t):=f_1(t)-f_2(t)$ 处处避开 $3\mathbb{Z}$，由介值定理被锁死在单个开带 $(3k, 3k+3)$ 内；又端点异色迫使 $\lfloor f_1(t)\rfloor - \lfloor f_2(t)\rfloor \notin 3\mathbb{Z}$，故 $t=0,1$ 均落入二元集 $\{3k+1, 3k+2\}$，立得
  \[
  \bigl|\operatorname{Ind}_{\mathbb{Z}}(f_1) - \operatorname{Ind}_{\mathbb{Z}}(f_2)\bigr| \le 1.
  \]
  \item \emph{(\texttt{unconditional\_tripod\_impossibility})} 不存在三条连续曲线 $\gamma_1,\gamma_2,\gamma_3:[0,1]\to X_{abc}$（端点单色且首尾异色，故 $\operatorname{Ind}_{\mathbb{Z}}(f_i)\neq 0$）满足反向互补三叉戟 $\gamma_1(1-\cdot)\sim\gamma_2$、$\gamma_2(1-\cdot)\sim\gamma_3$、$\gamma_3(1-\cdot)\sim\gamma_1$——因反向使指标反号，得 $|-\operatorname{Ind}(f_i)-\operatorname{Ind}(f_{i+1})|\le 1$，三个非零整数不可能两两异号！
\end{enumerate}
\end{theorem}

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figures/fig1_continuous_nerve_and_tripod.pdf}
  \caption{\textbf{连续重心神经映射与万有覆盖缠绕数引擎（\texttt{F07--F08}，高清矢量图）}。左：开三色域上的连续重心神经 $\Phi_{abc}: X_{abc}\to\partial\Delta^2\cong S^1$ 及 P2-无关单位距分离律；右：即使面对野生震荡边界，万有覆盖提升差 $F(t)=f_1(t)-f_2(t)$ 仍被永久锁入单一周期开带 $(3k, 3k+3)$，迫使 $|\operatorname{Ind}_{\mathbb{Z}}(f_1)-\operatorname{Ind}_{\mathbb{Z}}(f_2)|\le 1$ 并击毙三叉戟。}
  \label{fig:nerve}
\end{figure}

% ====================================================================
\section{主峰 A 闭环——\texttt{(N4)} 下零 \texttt{fa}/\texttt{3col}/\texttt{P2} 完整证明 (\texttt{F09, F12, F14, F15.1})}
\label{sec:peakA}

本节在不假设任何 \texttt{fa}、\texttt{3col}、\texttt{P2} 或光滑边界的前提下，完全闭合主峰 A：即排除一切不存在 $\ge 4$-色顶点的正常 6-染色地图（假设 \texttt{(N4)}：$\forall w\in\mathbb{R}^2$，不存在 4 个互异色同时满足 $w\in\bigcap_{j=1}^4\overline{U_{c_j}}$）。

\subsection{扩张三色神经域 $\widetilde{X}_{abc}$ 与精确连续 M-2 二分律（\texttt{F09}）\tagproof{}}
将神经域扩张至允许接触外部颜色的\textbf{扩张三色神经域}：
\[
\widetilde{X}_{abc} := \Bigl\{x\in\mathbb{R}^2 : \bigl(x\in\overline{U_a}\cup\overline{U_b}\cup\overline{U_c}\bigr) \;\wedge\; \neg\bigl(x\in\overline{U_a}\cap\overline{U_b}\cap\overline{U_c}\bigr)\Bigr\}.
\]
显然 $X_{abc}\subseteq\widetilde{X}_{abc}$，且 $\widetilde{X}_{abc}$ 包含一切只接触 $\{a,b,c\}$ 中 1 色或 2 色的断点与 4-色顶点。

\begin{theorem}[连续版 Path II 定理 \texttt{M-1 $\sim$ M-3}，\texttt{F09.1--F09.3}]
\label{thm:f09_ext}
\begin{enumerate}[leftmargin=1.5em,itemsep=1.5pt]
  \item \emph{(\texttt{extended\_\allowbreak{}nerve\_\allowbreak{}continuousOn\_\allowbreak{}and\_\allowbreak{}boundary}, \texttt{M-1})} $\Phi_{abc}$ 在整个 $\widetilde{X}_{abc}$ 上无条件连续且映入 $\partial\Delta^2$。
  \item \emph{(\texttt{extended\_\allowbreak{}nerve\_\allowbreak{}unit\_\allowbreak{}sep\_\allowbreak{}or\_\allowbreak{}ss\_\allowbreak{}arc}, \texttt{M-2})} 对任意 $x\in\widetilde{X}_{abc}$ 与 $y\in X_{abc}$ 满足 $\|x-y\|=1$：若 $\Phi_{abc}(x)=\Phi_{abc}(y)$，则必存在互异两色 $p,q\in\{a,b,c\}$ 使得 \texttt{OnOpenSSArc U x y p q}（即 $x,y\in\overline{U_p}\cap\overline{U_q}$，且存在 $r>0$ 使 $B(y,r)$ 避开其余 4 色闭包，同时开弧 $\omega(x)\cap B(y,r)$ 避开开集 $U_p\cup U_q$）。特别地，若 $x$ 仅接触 $\{a,b,c\}$ 中至多 1 色（$|Z_{abc}(x)|=1$），则必无条件有 $\Phi_{abc}(x)\neq\Phi_{abc}(y)$！
  \item \emph{(\texttt{extended\_\allowbreak{}band\_\allowbreak{}lemma\_\allowbreak{}unobstructed}, \texttt{M-3})} 对任意在每点均避开 M-2 开 SS-弧碰撞的互补曲线 $\gamma_1,\gamma_2:[0,1]\to\widetilde{X}_{abc}$（端点落于 $X_{abc}$ 且单色），严格成立 $|\operatorname{Ind}_{\mathbb{Z}}(f_1)-\operatorname{Ind}_{\mathbb{Z}}(f_2)|\le 1$。
\end{enumerate}
\end{theorem}
\begin{proof}
(1) 与定理~\ref{thm:f07_nerve} 相同。(2) 若 $\Phi_{abc}(x)=\Phi_{abc}(y)$，则 $x,y$ 共享 $\{a,b,c\}$ 中的零坐标集 $Z$（$|Z|\in\{1,2\}$）。若 $|Z|=\{p\}$，则 $y\in X_{abc}$ 仅属 $\overline{U_p}$，故存在球 $B(y,r)$ 内每点均着色 $p$；由 $x\in\overline{U_p}$ 取 $x'\in U_p\cap B(x,r)$ 并平移 $y'=y+(x'-x)\in B(y,r)$ 即得距 $1$ 同色 $p$ 矛盾！故必有 $|Z|=2$（设为 $\{p,q\}$），再由 $y\in X_{abc}$ 避开其余 4 色闭包与定理~\ref{thm:f01_basic}(1) 即得 \texttt{OnOpenSSArc U x y p q}。(3) 由 (2) 立得 $\forall t,\;\Phi_{abc}(\gamma_1(t))\neq\Phi_{abc}(\gamma_2(t))$，接入 \texttt{F08} 覆盖提升论证即证。
\end{proof}

\subsection{双锥排斥与 \texttt{(N4)} 下三核心定理的完全闭环（\texttt{F12, F14, F15.1}）\tagproof{}}

\begin{theorem}[开双锥排斥与零 \texttt{fa} 无 SS-弧律，\texttt{F12.1--F12.2}]
\label{thm:f12_cone}
若 $\operatorname{DirAt}(p, U)$ 包含任一正张单位三元组（$c_1 v_1+c_2 v_2+c_3 v_3=0$，$c_i>0$，$v_1,v_2$ 张成 $\mathbb{R}^2$）——特别地，若 $\operatorname{DirAt}(p, U)$ 包含某单位向量 $\pm e$ 附近的任意开双锥——则任何预连通内片或外片 $R\subseteq U$ 均不能在 $\omega(p)$ 的任意点聚敛。对 \texttt{SAT-6} 三色顶点 $p\in V_3$，此律无条件禁止 $\omega(p)$ 上存在任何开 $H_p|H_p$ SS-弧（零 \texttt{fa} 版 \texttt{(N1)}）。
\end{theorem}
\begin{proof}
对开双锥 $\pm e$（半径 $\delta>0$）与正交单位向量 $f\perp e$，取 $\varepsilon = \min(\delta/4, 1/2)$、$r = \sqrt{1+\varepsilon^2}$、$c=r^{-1}$，显式构造单位三元组 $v_1 = c(e+\varepsilon f)$、$v_2 = c(e-\varepsilon f)$、$v_3 = -e$，满足 $1\cdot v_1 + 1\cdot v_2 + 2c\cdot v_3 = 0$。若 $R\subseteq U$ 在 $v\in\omega(p)$ 聚敛，则由定理~\ref{thm:f01_b1b2} 对 $v_1,v_2,v_3$ 同号锁定 $\langle v_i, v-p\rangle \ge 0$（或 $\le 0$），与正线性组合为 $0$ 迫使 $\langle v_1, v-p\rangle = \langle v_2, v-p\rangle = 0$，推出 $v-p=0$，与 $\|v-p\|=1$ 矛盾！
\end{proof}

\begin{theorem}[主峰 A \texttt{(N4)} 零 \texttt{fa}/\texttt{3col}/\texttt{P2} 完整闭环，\texttt{F14, F15.1}]
\label{thm:peakA_closure}
在假设 \texttt{(N4)}（\texttt{NoFourColorVertex U}）下，对任意互补三色剖分 $\{a,b,c\}\sqcup\{d,e,f\} = \mathrm{Fin}\,6$：
\begin{enumerate}[leftmargin=1.5em,itemsep=1.5pt]
  \item \emph{（封杀 \texttt{3+3} 菱形与 SV Corollary~3.2，\texttt{F14.1}）} 不存在点 $w\in\mathbb{R}^2$ 同时接触 $\{a,b,c\}$ 中两异色与 $\{d,e,f\}$ 中两异色。故两不交型 $V_3$ 顶点不可能共享不可避免断点。
  \item \emph{（断点绝对免 M-2 碰撞，\texttt{F14.2}）} 任何不可避免断点 $x$（接触 $\{d,e,f\}$ 中 $\ge 2$ 异色与 $\{a,b,c\}$ 中 $\ge 1$ 色）必恰接触 $\{a,b,c\}$ 中唯一 1 色（$|Z_{abc}(x)|=1$），从而 $x\in\widetilde{X}_{abc}$、$\neg\texttt{OnOpenSSArc U x y p q}$ 处处成立，且对任意 $y\in X_{abc}$ 满足 $\|x-y\|=1$ 恒有 $\Phi_{abc}(x)\neq\Phi_{abc}(y)$。
  \item \emph{（跨断点 Band Lemma 与三叉戟禁行，\texttt{F14.3, F15.1}）} 对任意在每时刻至多一端落于 \texttt{(N4)} 不可避免断点的互补曲线对 $\gamma_1,\gamma_2:[0,1]\to\widetilde{X}_{abc}$，精确成立 $|\operatorname{Ind}_{\mathbb{Z}}(f_1)-\operatorname{Ind}_{\mathbb{Z}}(f_2)|\le 1$；进而任意三条满足 \texttt{N4CompPairRegular} 的互补曲线无法构成三叉戟（\texttt{n4\_unconditional\_tripod\_impossibility}），完全无条件闭合 SV Lemma~17！
\end{enumerate}
\end{theorem}
\begin{proof}
(1) 若 $w$ 接触 $p_1\neq p_2\in\{a,b,c\}$ 及 $q_1\neq q_2\in\{d,e,f\}$，则 $\{p_1,p_2,q_1,q_2\}$ 为 4 个互异色，直接违背 \texttt{(N4)}。(2) 同理若 $x$ 接触 $\{a,b,c\}$ 中两异色并接触外部两异色即得 4 色矛盾，故 $|Z_{abc}(x)|=1$，由定理~\ref{thm:f09_ext}(2) 立得免碰撞。(3) 将 (2) 代入 \texttt{F09.3} 得跨断点 Band Lemma；对三叉戟三臂 $\gamma_1,\gamma_2,\gamma_3$ 反向应用 \texttt{F14.3} 得 $|-\operatorname{Ind}(f_1)-\operatorname{Ind}(f_2)|\le 1$ 等三式，结合端点异色 $\operatorname{Ind}(f_i)\neq 0$ 立得整数奇偶矛盾。
\end{proof}

% ====================================================================
\section{主峰 B ($\le 4$-色地图) 单圆与多点刚性的精确前沿 (\texttt{F10--F13, F15.4})}
\label{sec:peakB}

放开 \texttt{(N4)} 允许 4-色顶点 $u\in V_4$（设 $H_u = \{0,1,2,3\}$ 为中心色，$M_u = \{4,5\}$ 为余色）后，单位圆 $\omega(u)$ 上可出现开 SS-弧（一侧为 $H_u$ 内色、另一侧为 $H_u$ 外色）。本节给出 $\le 4$-色地图下单圆与多 $u$ 刚性的精确最优界。

\subsection{SS-弧普适刚性：端点属 $V_{\ge 3}$ 与严格 $<60^\circ$ 弧长律（\texttt{F13.1--F13.2}）\tagproof{}}

\begin{theorem}[极大 SS-弧端点律，\texttt{F13.1: maximal\_ss\_arc\_no\_bichromatic\_endpoint}]
若 $u$ 处 $\operatorname{DirAt}(u, U_a, \theta_a)$（$\langle\theta_a, q-u\rangle>0$）与 $\operatorname{DirAt}(u, U_b, \theta_b)$（$\langle\theta_b, q-u\rangle<0$）成立（$q\in\omega(u)$），则任何预连通外片 $R_{\mathrm{out}}\subseteq U_a$ 与任何预连通内片 $R_{\mathrm{in}}\subseteq U_b$ 均不能在 $q$ 聚敛。从而极大开 $a|b$ SS-弧无法在双色点终止，其两端点必属 $V_{\ge 3}$（每条极大开 SS-弧均为平面地图的完整边）。
\end{theorem}
\begin{proof}
由定理~\ref{thm:f01_b1b2}，外片 $U_a$ 在 $q$ 聚敛要求 $\langle\theta_a, q-u\rangle\le 0$，内片 $U_b$ 在 $q$ 聚敛要求 $\langle\theta_b, q-u\rangle\ge 0$，均与严格不等号矛盾。
\end{proof}

\begin{theorem}[开 SS-弧严格 $<60^\circ$ 定理，\texttt{F13.2: ss\_arc\_angular\_length\_lt\_sixty}]
\label{thm:lt60}
设 $(e, f)$ 为 $\mathbb{R}^2$ 标准正交基，$x_0 = u + e$，$x_1 = u + \frac{1}{2}e + \frac{\sqrt{3}}{2}f$（夹角 $60^\circ$，距 $1$）。若开集 $U_b$ 满足 \texttt{UnitFree} 且 $x_1\in\overline{U_b}$，则不存在 $\rho>0$ 使 $B(x_0,\rho)$ 内位于 $\omega(u)$ 外侧（$\|z-u\|>1$）且 $f$-正侧（$\langle z-u, f\rangle > 0$）的点全属 $U_b$。从而\textbf{任意开 SS-弧的张角严格 $< 60^\circ$}！
\end{theorem}
\begin{proof}
取 $t := \rho / 4 > 0$，用单位圆精确有理参数化 $\mathrm{co} := \frac{1-t^2}{1+t^2}$、$\mathrm{si} := \frac{2t}{1+t^2}$（$\mathrm{co}^2+\mathrm{si}^2=1$）定义 $\omega(x_1)$ 上的点
\[
z(t) := x_1 + \Bigl(\tfrac{1}{2}\mathrm{co} + \tfrac{\sqrt{3}}{2}\mathrm{si}\Bigr) e + \Bigl(-\tfrac{\sqrt{3}}{2}\mathrm{co} + \tfrac{1}{2}\mathrm{si}\Bigr) f.
\]
纯代数展开即得四条精确恒等式：
\begin{enumerate}[leftmargin=1.5em,itemsep=1pt]
  \item $\|z(t)-x_1\|^2 = \bigl(\frac{1}{4}+\frac{3}{4}\bigr)(\mathrm{co}^2+\mathrm{si}^2) = 1$；
  \item $\|z(t)-u\|^2 = 1 + (1-\mathrm{co}) + \sqrt{3}\,\mathrm{si} = 1 + \dfrac{2t^2 + 2\sqrt{3}t}{1+t^2} > 1$；
  \item $\langle z(t)-u, f\rangle = \frac{\sqrt{3}}{2}(1-\mathrm{co}) + \frac{1}{2}\mathrm{si} > 0$；
  \item $\|z(t)-x_0\|^2 = 2(1-\mathrm{co}) = \dfrac{4t^2}{1+t^2} \le 4t^2 = \dfrac{\rho^2}{4} < \rho^2$。
\end{enumerate}
故 $z(t)\in U_b$ 且 $\|z(t)-x_1\|=1$，与 $x_1\in\overline{U_b}$ 违背定理~\ref{thm:f01_basic}(1)！
\end{proof}

\subsection{$V_4$ 最小 SS-弧重数最优界：$k=0,1$ 灭绝与 $k=2$ 零公理紧界（\texttt{F10, F13.3, F15.4}）\tagproof{}}
\begin{theorem}[$V_4$ 最小 SS-弧重数精确刻画]
\label{thm:v4_multiplicity}
对 $\le 4$-色地图中任意 4-色顶点 $u\in V_4$（设 $\Sigma_{SS}(u)$ 为 $\omega(u)$ 上极大开 SS-弧族）：
\begin{enumerate}[leftmargin=1.5em,itemsep=1.5pt]
  \item \emph{（$k=0$ 灭绝，\texttt{F10.1--F10.4}）} 若 $\Sigma_{SS}(u)=\varnothing$，则任意 $M_u$-交点的正六边形轨道 $x_0,\dots,x_5$ 处由号角横截排斥（\texttt{F10.1--F10.3}，对 0-角尖角亦成立）强制相邻顶点上的 $H_u$ 色对完全不交；通过 $\mathrm{Fin}\,4$ 双射 $\sigma$ 压缩至 $2^4=16$ 种布尔定向，机器证明（\texttt{p18\_hexagon\_4color\_impossible}）不存在四色 \texttt{B1/B2} 允许弧覆盖 $S^1$。故 $\Sigma_{SS}(u)\neq\varnothing$（将 \texttt{P1-8} 升级为无条件总矛盾）。
  \item \emph{（$k=1$ 灭绝 $\implies |\Sigma_{SS}(u)|\ge 2$，\texttt{F13.3}）} 若仅有 $k=1$ 条开 SS-弧 $J_1$，由定理~\ref{thm:lt60} 知其长度 $<60^\circ$，故 $\omega(u)\setminus\overline{J_1}$ 长 $>300^\circ$ 必含 $M_u$-交点，其 $60^\circ$-轨道至多 1 点 $x_0$ 落于 $\overline{J_1}$（即使 $x_0$ 为端点，仅给出弱化的单侧排斥 $b_0\notin\{a_1,b_1\}$ 与 $a_0\notin\{a_5,b_5\}$）。然而四条交点边 $(1,2),(2,3),(3,4),(4,5)$ 的全不交性迫使 $\{a_5,b_5\}=\{a_1,b_1\}$，从而仍推出 $a_0,b_0\notin\{a_1,b_1\}$（即 $\{a_0,b_0\}=\{a_2,b_2\}$），直接归约回 \texttt{F10.4} 矛盾（\texttt{single\_ss\_arc\_4color\_hexagon\_impossible}）！故必有 $|\Sigma_{SS}(u)|\ge 2$。
  \item \emph{（$k=2$ 单圆精确最优，\texttt{F15.4}，0 公理认证）} 构型 \textbf{\texttt{CE-9A}}（由 \texttt{Oracle~7B-Fast/8A} 发现）仅取两条对径 SS-弧 $J_1=[0^\circ,10^\circ]$（$0_{\mathrm{in}}|1_{\mathrm{out}}$）、$J_2=[170^\circ,180^\circ]$（$1_{\mathrm{in}}|0_{\mathrm{out}}$）配四处交点 $60^\circ(0|2)$、$120^\circ(3|1)$、$240^\circ(2|0)$、$300^\circ(1|3)$，在 Lean~4 内核中以\textbf{严格 0 公理}认证（\texttt{ce9a\_sharp\_two\_ss\_arc\_v4\_n3\_survivor}）其覆盖全部 36 个 $10^\circ$ 扇区、四色允许宽度均 $\ge 50^\circ$ 且严格满足 \texttt{(N3)} 不可降色（$A_0\cap A_2 = A_1\cap A_3 = \varnothing$）。
\end{enumerate}
\end{theorem}

\subsection{多点刚性与击毙单中心障碍 \texttt{CE-8}（\texttt{F11--F12}）\tagproof{}}
\begin{itemize}[leftmargin=1.5em,itemsep=2pt]
  \item \textbf{单 M-2 碰撞角对 Band Lemma 拓扑免疫（\texttt{F11.1--F11.2}）}：因 $S^1\setminus\{\theta_*\}$ 依然连通，即便 $\omega(p)$ 上存在 1 个 M-2 碰撞角，周期提升差仍锁死于单一周期带 $(3k, 3k+3)$，完整保持 $6k+2\le m(p)\le 6k+4 \implies |m(p)|\ge 2$（\texttt{periodic\_single\_collision\_full\_band\_ge\_two}）。
  \item \textbf{单 $u$ 轨道上限 $\le 3$ 与击毙 \texttt{CE-8}（\texttt{F11.3--F11.5}）}：单 $u$ 造成双侧 M-2 碰撞需 $w_\pm$ 处 $c|d$ 反向（\texttt{F11.3}）；64-定向机器证明（\texttt{alternating\_ss\_hexagon\_fails\_cover}，\texttt{P1-10}）导出任意 $60^\circ$-轨道上至多 3 个点被同一 $u$ 双侧阻塞（\texttt{two\_sided\_m2\_orbit\_at\_most\_three}），结合 \texttt{F10} 直接否决了 \texttt{CE-8} 作为单 $u$ Band Lemma 障碍的有效性。
  \item \textbf{多 $u$ 协作对径锁与 6 中心上限（\texttt{F12.3--F12.4}）}：对 \texttt{SAT-6} $p\in V_3$，若两 4-色顶点 $u_1,u_2\in\omega(p)$ 对同一对 $\{a,b\}\subset H_p$ 双侧为坏，利用 Cauchy--Schwarz 沿 $e=(u_1\mp u_2)/\|u_1\mp u_2\|$ 切出 $U_m$ 开双锥，由定理~\ref{thm:f12_cone} 迫使 $u_2=u_1$ 或精确对径 $u_2=2p-u_1$（\texttt{same\_pair\_m2\_must\_be\_antipodal}）；因 $H_p$ 仅有 3 对无序色，故 $\omega(p)$ 上总 M-2 中心数 $\le 6$（\texttt{at\_most\_six\_m2\_centers\_on\_v3\_circle}）。
\end{itemize}

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figures/fig2_ce9a_and_architecture.pdf}
  \caption{\textbf{主峰 B 精确单圆前沿（\texttt{CE-9A}）与全库 15 模块 Lean~4 架构图（\texttt{F01--F15}，高清矢量图）}。左：\texttt{F15.4} 零公理认证的双弧 $V_4$ 存活体 \texttt{CE-9A}（$k=0$ 死于 \texttt{F10}、$k=1$ 死于 \texttt{F13.3}、$k=2$ 紧达）；右：全部 15 个模块 64 条定理的依赖拓扑与主峰 A 闭环 / 主峰 B、C 开放边界总览。}
  \label{fig:ce9a_dag}
\end{figure}

% ====================================================================
\section{主峰 C ($V_6 / V_5$)：\texttt{CE-2} 灭绝、横截封锁与新前沿 \texttt{CE-10}}
\label{sec:peakC}

\noindent\textbf{锚定 Lean~4 模块}：\texttt{F13.4}, \texttt{F14.4}, \texttt{F15.2--F15.3}；辅助计算预言机：\texttt{Oracle~9A--9F}。

\subsection{横截四色封锁定理（\texttt{F13.4}）\tagproof{}}
\begin{theorem}[单位圆横截穿入与四色闭包排斥，\texttt{F13.4}]
\label{thm:f13_4}
设 $0 < \|z-u\| < 2$，$r=\|z-u\|$，$e=r^{-1}(z-u)$，$f\perp e$ 为单位向量，$c=r/2\in(0,1)$，$s=\sqrt{1-c^2}>0$，$w_\pm = u + ce \pm sf$ 为 $\omega(z)\cap\omega(u)$ 的两交点。则 $\omega(z)$ 上过 $w_+$ 的有理圆弧 $p(t) = z + (-c\,\mathrm{co}-s\,\mathrm{si})e + (s\,\mathrm{co}-c\,\mathrm{si})f$ 满足精确恒等式：
\[
\|p(t)-w_+\|^2 = \frac{4t^2}{1+t^2}, \qquad \|p(t)-u\|^2 = 1 + \frac{8ct(ct-s)}{1+t^2}.
\]
取 $t_1 = \min(\rho/4, s/(2c)) > 0$ 得 $\|p(t_1)-u\|<1$，取 $t_2 = \rho/4 > 0$ 得 $\|p(-t_2)-u\|>1$（因 $8c(-t_2)(c(-t_2)-s) = 8ct_2(ct_2+s) > 0$）。故若 $w_\pm$ 分别落在开 SS-弧 $a_\pm|b_\pm$ 上，则由定理~\ref{thm:f01_basic}(1) 得 $z \notin \overline{U_k}$ 对全部四色 $k\in\{a_+, b_+, a_-, b_-\}$ 同时成立（\texttt{v6\_\allowbreak{}unit\_\allowbreak{}circle\_\allowbreak{}crossing\_\allowbreak{}forbids\_\allowbreak{}four\_\allowbreak{}colors}）。
\end{theorem}

\subsection{\texttt{CE-2} 的双重击杀：零松弛锁死（\texttt{F14.4}）与无条件灭绝（\texttt{F15.2}）\tagproof{}}
对经典 6-弧 $60^\circ$ 构型 \texttt{CE-2}（$(60k, 60k+60): k_{\mathrm{in}}|(k+3)_{\mathrm{out}}$）：
\begin{enumerate}[leftmargin=1.5em,itemsep=1.5pt]
  \item \textbf{外月牙 64-情形零松弛锁死（\texttt{F14.4}）}：由定理~\ref{thm:f13_4}，每个顶点 $v_j=u+e_{60j}$ 外侧月牙仅允许 $\{(j+1)\bmod 6, (j+4)\bmod 6\}$ 两色，迫使全部 6 个顶点 $v_0,\dots,v_5$ 均为 $\ge 5$-色顶点。Lean~4 对 $2^6=64$ 种外月牙色选择穷举证毕（\texttt{ce2\_outer\_crescent\_locks\_force\_unique\_60deg\_sectors}）：60 种无法覆盖 $S^1$，2 种交替型（`[1,0,1,0,1,0]` 与 `[0,1,0,1,0,1]`）将中心 3 色压为空，唯二均匀手性将中心 6 扇区锁死为无重叠的精确 $60^\circ$（零角松弛）。
  \item \textbf{任意 $V_6$ 需 $\ge 7$ 条 SS-弧——正式击毙 \texttt{CE-2}（\texttt{F15.2}）}：由定理~\ref{thm:lt60}（每条开 SS-弧张角严格 $<60^\circ$），任何将 $360^\circ$ 剖分为 $m$ 条开 SS-弧的分解满足 $\sum_{i=1}^m L_i = 360^\circ$ 且 $\forall i,\, L_i < 60^\circ$，立得 \textbf{$m \ge 7$}（\texttt{v6\_requires\_at\_least\_seven\_arcs\_and\_two\_orbits}），且 $m\ge 7$ 个圆周顶点必跨越\textbf{至少 2 条}不同 $60^\circ$-轨道。原 6-弧 $60^\circ$ 反例 \texttt{CE-2} 至此被无条件彻底击毙！
\end{enumerate}

\subsection{新单圆前沿 \texttt{CE-10}（\texttt{F15.3} 零公理认证）及其二维 $0<r<2$ 崩塌 \tagproof{}+\tagcomp{}}
\texttt{Oracle~9A} 在严格 $<60^\circ$ 约束下发现了全新的 12-弧 $30^\circ$ 构型 \textbf{\texttt{CE-10}}：
\[
\texttt{CE-10} = \bigl[(0,3),\,(4,5),\,(1,2),\,(3,0),\,(4,5),\,(2,1),\,(3,0),\,(5,4),\,(2,1),\,(0,3),\,(5,4),\,(1,2)\bigr].
\]
\texttt{F15.3}（\texttt{ce10\_twelve\_arc\_v6\_local\_survivor}）在 Lean~4 内核中以\textbf{严格 0 公理}认证 \texttt{CE-10} 同时满足：(i) 全部 12 段弧长均为 $30^\circ < 60^\circ$ 且相邻内外色均不重复（完全规避 \texttt{F13.2}）；(ii) 所有 $60^\circ$-弦色对完全不交；(iii) 6 个中心 \texttt{B1/B2} 允许扇区构成无重叠 $60^\circ$ 满覆盖；(iv) 凭借 $90^\circ$-准周期性，全部 12 顶点同时无损满足 \texttt{F13.4 + F01.6} 外月牙锁。

\medskip\noindent\textbf{二维 $0<r<2$ 关键计算发现（\texttt{Oracle~9B--9E}，\tagcomp{}）}：虽然 \texttt{CE-10} 是完美的\textbf{单圆}存活体，但当我们将已证明的定理~\ref{thm:f13_4} 应用于 $0 < r < 2$ 内的点组时，\texttt{Oracle~9B--9C} 发现存在显式 3 点精确单位正三角形（外侧 1 点 + 内侧 2 点，跨弧角余量 $0.676^\circ$）：
\[
P_0 = (1.28448,\; 0.32026),\quad P_1 = (0.32321,\; 0.59589),\quad P_2 = (0.56514,\; -0.37440),
\]
其三顶点在 \texttt{F13.4} 下同时仅允许同一对颜色 $\{0, 3\}$，由鸽巢原理立即致死！更惊人的是，\texttt{Oracle~9C--9E} 穷举验证：全部 $D=2$（$30^\circ$ 格，48/48 组）、全部 $D=3$（$20^\circ$ 格，500/500 组）及微扰 \texttt{CE-2}（$59^\circ+1^\circ$ 至 $30^\circ+30^\circ$，7/7 组）均在 $0<r<2$ 内死于单个 2-色单位正三角形 $C_3$（因尚未对任意非均匀弧长完成通用 Lean 证明，本文严格将其标为 \tagcomp{} 而非 \tagproof{}）。

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figures/fig3_f13_2_and_ce10.pdf}
  \caption{\textbf{$V_6$ 战线核心进展（\texttt{F13.2, F15.2--F15.3} 与 \texttt{Oracle~9C}，高清矢量图）}。左：\texttt{F13.2} 有理弧 $z(t)\in\omega(x_1)$ 穿入 $U_b$ 撞毁 \texttt{F01.1}，彻底击毙 \texttt{CE-2}；右：Lean~4 零公理认证的 12-弧 $30^\circ$ 单圆存活体 \texttt{CE-10}（\texttt{F15.3}），并叠绘其在 $0<r<2$ 内被 $\{0,3\}$-单色对正三角形 $P_0P_1P_2$ 击毙的 \texttt{Oracle~9C} 计算见证。}
  \label{fig:v6_ce10}
\end{figure}

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.98\textwidth]{figures/fig4_ce2_wheel_and_annulus_transition.pdf}
  \caption{\textbf{历史对照：固定轮 \texttt{CE-2} 单点灭绝与固定网格环域相变（\texttt{F03} \& \texttt{Oracle~4A/8C}，高清矢量图）}。左：\texttt{CE-2} 在 $r_0\ge 5/4$ 处被单点 $p_*=(9/5,0)$ 经 6 见证点 $q_0\dots q_5$ 击毙；右：极坐标环域（\texttt{Oracle~4A}）与生命之花 80 面严格 IVT 剖分（\texttt{Oracle~8C}）均在 $r\le 2.05$ 内全线 \texttt{UNSAT}。}
  \label{fig:v6_old}
\end{figure}

% ====================================================================
\section{人类数学命题与 Lean~4 形式化的严格等价性证明}
\label{sec:equiv}

为防止任何“定义偷换”、“空真前提”或“隐藏公理”质疑，本节逐项审计 Lean~4 代码与正文数学陈述之间的逐字语义等价性。

\subsection{核心定义语义映射表}
\begin{center}
\renewcommand{\arraystretch}{1.15}
\footnotesize
\begin{longtable}{>{\raggedright\arraybackslash}p{4.3cm} >{\raggedright\arraybackslash}p{4.9cm} >{\raggedright\arraybackslash}p{6.1cm}}
\toprule
\textbf{Lean~4 标识符 / 假设} & \textbf{精确 Lean~4 类型表达式} & \textbf{人类数学语义与自动蕴含性质} \\
\midrule
\endhead
\texttt{Plane} & \texttt{EuclideanSpace $\mathbb{R}$ (Fin 2)} & 欧氏平面 $\mathbb{R}^2$（标准 $L^2$ 范数与内积） \\
\texttt{hproper} & \texttt{$\forall$ p q, dist p q = 1 $\to$ col p $\neq$ col q} & 正常 6-染色（Hadwiger--Nelson Condition~1） \\
\texttt{hopen / hU\_sub / hobs} & \texttt{IsOpen (U i)}, \texttt{z$\in$U i$\to$col z=i}, \texttt{$\forall$z, z$\in$closure (U (col z))} & 单色开区域族且全平面稠密覆盖（SV Observation~1）；与 \texttt{hproper} 自动推出 \texttt{UnitFree (U i)} \\
\texttt{ThreeColorDomain U a b c} & \texttt{($\forall$k$\notin$\{a,b,c\}, x$\notin$cl(U k)) $\wedge$ $\neg$(x$\in$cl(U a)$\cap$cl(U b)$\cap$cl(U c))} & 开三色神经域 $X_{abc}$（无 \texttt{fa}/\texttt{lf} 即可证开集） \\
\texttt{ExtendedThreeColorDomain} & \texttt{(x$\in$cl(U a)$\cup$cl(U b)$\cup$cl(U c)) $\wedge$ $\neg$(x$\in$cl(U a)$\cap$cl(U b)$\cap$cl(U c))} & 扩张三色神经域 $\widetilde{X}_{abc}$（含全部 1/2-色断点与 4-色点） \\
\texttt{NoFourColorVertex U} & \texttt{$\forall$w c$_1$..c$_4$ 互异, $\neg$(w$\in\bigcap$ cl(U c$_j$))} & 假设 \texttt{(N4)}：平面无任何 $\ge 4$-色顶点 \\
\texttt{coverMap : $\mathbb{R}\to$ Fin 3$\to\mathbb{R}$} & 3-周期分段线性映射至 $\partial\Delta^2$ & 万有覆盖 $\pi:\mathbb{R}\to\partial\Delta^2$，$\pi(s)=\pi(t)\iff s-t\in 3\mathbb{Z}$ \\
\bottomrule
\end{longtable}
\end{center}

\subsection{无隐含正则前提审计（源码定理头直抽）}
以下三段代码由构建脚本直接从磁盘已编译的 \texttt{F09}、\texttt{F14}、\texttt{F15} 源码中自动抽取，直观证实核心定理头中\textbf{不包含任何 \texttt{fa}、\texttt{3col}、局部有限性 \texttt{lf} 或边界光滑性前提}：

\begin{lstlisting}
""" + hdr_f09_2 + "\n\n" + hdr_f14_2 + "\n\n" + hdr_f15_1 + r"""
\end{lstlisting}

\subsection{离散内核认证（\texttt{F15.3}, \texttt{F15.4}）的连续欧氏等价性}
在 \texttt{F15.3}（\texttt{CE-10}）与 \texttt{F15.4}（\texttt{CE-9A}）中，我们以 30°（\texttt{Fin 12}）与 10°（\texttt{Fin 36}）等分将单位圆 $S^1$ 剖分为开扇区 $I_d = (d\Delta, (d+1)\Delta)$（中点 $\theta_d = (d+\frac{1}{2})\Delta$，其中 $\Delta=30^\circ$ 或 $10^\circ$）。对于顶点角 $\phi_v = v\Delta$，闭半平面条件 $\langle e_\theta, e_{\phi_v}\rangle = \cos(\theta - \phi_v) \ge 0$ 在整段开扇区 $I_d$ 上一致成立当且仅当其中点角距 $|\theta_d - \phi_v|_{\bmod 360^\circ} < 90^\circ$（因半平面边界 $\phi_v \pm 90^\circ$ 恰好落于网格节点 $v\pm 3\in\mathrm{Fin}\,12$ 或 $v\pm 9\in\mathrm{Fin}\,36$ 上，从不切分任何开扇区 $I_d$！）。在倍角整数坐标中，此条件与布尔谓词 \texttt{midpointInHalfPlane12Nat d v}（\texttt{diff $\le 6 \lor$ diff $\ge 18$}）及 \texttt{midpointInHalfPlane36Nat d v}（\texttt{diff $\le 18 \lor$ diff $\ge 54$}）\textbf{逐扇区严格逻辑等价}。两定理均通过 Lean~4 内核 \texttt{decide}（非 \texttt{native\_decide}）完成，因而公理足迹为\textbf{严格空集（0 公理）}。

\subsection{全部 64 条公开定理的 \texttt{\#print axioms} 完整核验输出}
执行联合审计脚本 \texttt{paper/run\_axiom\_audit.py}（调用本地 \texttt{lean.exe -R . paper/audit\_all\_64\_axioms.lean}），输出 \texttt{EXIT=0}、0 警告、0 \texttt{sorry}。全部 64 条定理的逐条公理清单如下（严格落于 \texttt{\{propext, Classical.choice, Quot.sound\}}，无任何 \texttt{sorryAx}、\texttt{Lean.ofReduceBool} 或自定义公理）：
\begin{lstlisting}[basicstyle=\ttfamily\tiny]
""" + axioms_block + r"""
\end{lstlisting}

% ====================================================================
\section{终极开放问题与不可约全局壁垒（Open Problems）}
\label{sec:open}

本研究在完全拆除 \texttt{fa}、\texttt{3col} 与 \texttt{P2} 的方向上彻底闭合了主峰 A（\texttt{(N4)}），并以零公理机器认证的 \texttt{CE-9A} 与 \texttt{CE-10} 精确锁死了单圆局部论证的理论天花板。通往完全无条件 $\chi_{\mathrm{map}}(\mathbb{R}^2)=7$ 的真正未解核心现已收敛为两条彼此独立的全局路线 \taganal{}：

\begin{enumerate}[leftmargin=1.6em,itemsep=4pt]
  \item \textbf{全局二维拓扑路线（超越单圆 $\omega(u)$）}：必须攻克以下三个不可约壁垒：
  \begin{itemize}[leftmargin=1.4em,itemsep=2pt]
    \item \textbf{壁垒 B1（\texttt{All-}$V_4$ 地图的全局刚性）}：当 $V_3 = \varnothing$ 时，因 \texttt{CE-9A/9B} 已实现 $|\Sigma_{SS}(u)|=2$ 且与 4-正则平面图 $E=2V$ 持平，单圆与朴素欧拉计边均无法产生矛盾；需在有界盘 $B(0, R)$ 上构造作用于 10 组互补三色界面 $\Gamma_{A|B} = K_A\cap K_B$ 或 $V_4$ 单位距图 $G_{V_4}$ 的全局二维同调/角亏缺不变量。
    \item \textbf{壁垒 B2（$D(p_0, 1)$ 内链终结于多个 $V_4$ 端点）}：即便存在满足 $|m(p_0)|\ge 2$ 的 $p_0\in V_3$，若 9 条入盘边界链终止于盘内多个 $V_4$ 顶点，则需绕过 `3+3` 菱形并将定理~\ref{thm:peakA_closure}(3) 的三叉戟或鸽巢引理推广至 $V_4$ 端点网络。
    \item \textbf{壁垒 C（一般 $V_5$ 与 $m\ge 7$ 型 $V_6$ 的全局二维灭绝）}：\texttt{Oracle~9B--9E} 已揭示 48/48 的 $D=2$ 与 500/500 的 $D=3$ 构型（含 \texttt{CE-10}）在 $0<r<2$ 内全线死于单个 2-色单位正三角形 $C_3$。将这一计算规律提升为对任意非均匀弧长 $m\ge 7$ 成立的通用证明（并同步处理 $V_5$ 的外环二维连通耦合），是彻底消灭 $V_5, V_6$ 的直接突破口。
  \end{itemize}
  \item \textbf{测度 / 一致覆盖率路线（Sokolov--Voronov 2025 Remark，原文第 930 行）}：若能对任意充分小 $\varepsilon > 0$ 建立禁区区间 $[1-\varepsilon, 1+\varepsilon]$ 上部分 6-染色的一致覆盖率上界 $\mu_6(\varepsilon) \le \mu_6^* < 1$（或构造顶点数为 $o(\varepsilon^{-1})$ 的 7-色 $[1-\varepsilon, 1+\varepsilon]$-禁区有限图），则利用任意局部有限地图边界的 1-维邻域测度 $\operatorname{Area}(N_\varepsilon(\mathcal{B}))\to 0$，可完全绕开 $V_3/V_4/V_5/V_6$ 分类，三行一步终结无条件 $\chi_{\mathrm{map}}(\mathbb{R}^2)=7$。
\end{enumerate}

\section*{致谢与复现声明}
作者感谢 Sokolov 与 Voronov 公开 \texttt{arXiv:2502.01958} 源码使逐行依赖审计成为可能，亦感谢 Mathlib4 社区提供坚实的欧氏空间与拓扑形式化基础设施。如首页脚注所披露，本研究的探索、计算预言机、Lean~4 证明脚本与初稿整理在 AI 辅助下完成，全部逻辑链路均经人工审校并由 Lean~4 内核与独立 Python 预言机确定性核验。完整复现包（含一键验证脚本 \texttt{paper/verify\_all.ps1}、全部 15 个 Lean~4 模块源码及 36 个 Python 预言机）均存档于本地项目工作区。

% ====================================================================
\appendix

\section{Lean~4 + Mathlib4 全库索引（15 模块、5,413 行、64 定理）}
\label{app:lean}

全部 15 个模块位于 \texttt{lean/MapChromatic\_F01..F15*.lean}（环境：\texttt{leanprover/lean4:v4.36.0-rc1} + 本地 Mathlib4）。下表由 \texttt{paper/lean\_metadata.json} 自动生成，确保与磁盘源码 100\% 一致：

\begin{center}
\renewcommand{\arraystretch}{1.15}
\scriptsize
\begin{longtable}{>{\raggedright\arraybackslash}p{4.8cm} >{\centering\arraybackslash}p{0.8cm} >{\centering\arraybackslash}p{0.7cm} >{\raggedright\arraybackslash}p{9.0cm}}
\toprule
\textbf{模块（省略前缀 \texttt{MapChromatic\_}）} & \textbf{行数} & \textbf{定理} & \textbf{全部公开定理名（0 \texttt{sorry}、标准公理）} \\
\midrule
\endhead
""" + app_a_table_body + r"""
\midrule
\textbf{合计（15 模块全部 \texttt{EXIT=0}）} & \textbf{5,413} & \textbf{64} & \textbf{0 错误、0 警告、0 \texttt{sorry}；2 条零公理定理（\texttt{F15.3}, \texttt{F15.4}）} \\
\bottomrule
\end{longtable}
\end{center}

\noindent\textbf{一键复现命令}：在项目根目录运行 \texttt{powershell -ExecutionPolicy Bypass -File paper\textbackslash verify\_all.ps1}，自动执行全部 15 模块联合加载、64 条定理 \texttt{\#print axioms} 校验及核心 Python 预言机回归测试。

\section{Python 计算预言机完整清单（\texttt{Oracle~1A--9F}，36 脚本）}
\label{app:oracles}

\begin{center}
\renewcommand{\arraystretch}{1.10}
\footnotesize
\begin{longtable}{>{\raggedright\arraybackslash}p{2.9cm} >{\raggedright\arraybackslash}p{4.1cm} >{\raggedright\arraybackslash}p{4.4cm} >{\raggedright\arraybackslash}p{4.0cm}}
\toprule
\textbf{预言机脚本组} & \textbf{测试对象} & \textbf{精确输出 \tagcomp{}} & \textbf{数学结论 \taganal{}} \\
\midrule
\endhead
\texttt{oracle\_1a} & 固定 6-色轮 \texttt{CE-2} & $r_0\ge 1.25$ 极小核 = 1 点 $(1.8,0)$ & 催生 \texttt{F03} 单点灭绝定理 \\
\texttt{oracle\_1b} & 单圆 1D 自由弧阈值 $\Theta_*$ & $\forall\Theta<6.0$ SAT（\texttt{CE-3}） & 封死单圆 1D 挤压路线 \\
\texttt{oracle\_1c / 2c} & 三角格与正方格周期环面 & $L=2,3,4$ 全 UNSAT（16-单元 MUS） & 关闭三角/正方格周期反例猜测 \\
\texttt{oracle\_2a / 2b} & 两圆 1D；$B(0,1)$ 点云 & 两圆 $\Theta\le 6$ SAT（\texttt{CE-4}）；点云 SAT & 单点云/两圆 1D 不足以封杀 \\
\texttt{oracle\_3a} & 野生边界 $y=x\sin(1/x)$ & $|k|<1$ 交点数按 $[30,316,3180]$ 发散 & 实证 P2 坏圆心不可数 \\
\texttt{oracle\_3b} & \texttt{SAT-6} + 单侧曲率 1D 挤压 & \texttt{CE-4} 死，\texttt{CE-6} 活；$\Theta\le 6$ SAT & 确认局部 1D 挤压触顶 \\
\texttt{oracle\_3c} & 15 组 Croft/Isbell 极限环面 & \textbf{15/15 全线 UNSAT}（0.00--0.03s） & 20 组多尺度周期环面均无 6-染色 \\
\texttt{oracle\_4a / 6a} & 极坐标环域 $V_6/V_5$（含退化内盘） & 固定内轮 $r\ge 1.85$ UNSAT；自由 $r=2.20$ UNSAT & 离散单元含禁区区间效应 \\
\texttt{oracle\_4b / 4c} & 二维自检与 60° 无弦律复测 & 捕获 \texttt{CE-4/6} 自冲突并撤回；现 \texttt{CE-7} & Rule-4 纠错典范 \\
\texttt{oracle\_5a--5c} & 一般 $V_6$ 全扇区 \texttt{B1/B2} & 扇区 $>120^\circ$ 27 节点 UNSAT & 界定全扇区单圆刚性 \\
\texttt{oracle\_5d} & 8 端点互 M-2 阻塞构型 & \texttt{CE-8} 过全部 7 项局部律 & 被 \texttt{F11.1b/F11.4} 单 $u$ 击毙 \\
\texttt{oracle\_6b--6d} & MUS 剖析与精确点云螺旋区 & 34-单元 $V_6$ MUS；螺旋区在 $r=2/\sqrt{3}$ 归零 & 点云在 $r\le 2$ 不足以杀一般 $V_6$ \\
\texttt{oracle\_7a / 7a\_check2} & $V_4$ 最小 SS-弧数（含弱端点） & $k=0, 1$ 严格 \textbf{0 解} & 直接促成 \texttt{F13.3}（$|\Sigma_{SS}|\ge 2$） \\
\texttt{oracle\_7b* / 8a} & $k=2$ 完整 M-弧+\texttt{B1/B2}+\texttt{(N3)} & 发现 \texttt{CE-9A} 与 \texttt{CE-9B} & 确证 $|\Sigma_{SS}|\ge 2$ 单圆最优 \\
\texttt{oracle\_7c--7e} & \texttt{CE-2} 外月牙奇圈与 $0<r<2$ & $D_{36}$ 无 $\le 11$ 奇圈；揭示外月牙 2-色区 & 促成 \texttt{F13.4} 与 \texttt{F14.4} \\
\texttt{oracle\_8c} & 生命之花三角格单位圆剖分 & $B(0,1.85)$（80 面，815 严格 IVT 边）\textbf{UNSAT} & 严格证实固定边界剖分在 $r\le 2$ 崩塌 \\
\texttt{oracle\_9a} & \texttt{F13.2} $<60^\circ$ 下 $V_6$ 搜索 & $D=2$（12 弧 $30^\circ$）发现 \texttt{CE-10} & 标定 \texttt{CE-2} 死亡后新单圆前沿 \\
\texttt{oracle\_9b--9f} & \texttt{CE-10} 及 $D=2,3$ 二维 $C_3$ 杀伤 & 48/48 ($D=2$)、500/500 ($D=3$)、7/7 微扰 \texttt{CE-2} 全死于 2-色 $C_3$；$m=7..11$ 等弧 0 解 & 揭示强力二维 $V_6$ 灭绝机制（\tagcomp{}，待一般非均匀弧形式化） \\
\bottomrule
\end{longtable}
\end{center}

\section{反例与自检撤回总档案（\texttt{CE-1} 至 \texttt{CE-10}）}
\label{app:ce}

\begin{center}
\renewcommand{\arraystretch}{1.12}
\footnotesize
\begin{longtable}{>{\raggedright\arraybackslash}p{1.6cm} >{\raggedright\arraybackslash}p{3.0cm} >{\raggedright\arraybackslash}p{2.6cm} >{\raggedright\arraybackslash}p{7.8cm}}
\toprule
\textbf{编号} & \textbf{名称} & \textbf{当前状态} & \textbf{精确几何作用与历史教训} \\
\midrule
\endhead
\texttt{CE-1} & 离散气泡陷阱 & \textbf{已修正底座} & 无预连通性时证伪朴素夹死与 \texttt{B1/B2}；催生 \texttt{F01} 预连通公理化 \\
\texttt{CE-2} & 6-色轮（$6\times 60^\circ$） & \textbf{已彻底击毙} & 曾证伪无 \texttt{fa} 下 SV Prop~6，现被 \texttt{F13.2+F15.2}（弧长 $<60^\circ\implies m\ge 7$）无条件灭绝 \\
\texttt{CE-3} & 单圆 $\Theta_*=6$ 证人 & \textbf{已彻底击毙} & 封死单圆 1D 挤压（\texttt{F03}），但被第二圆击毙（\texttt{F04}） \\
\texttt{CE-4/6} & 两圆 1D 幸存者 & \textbf{Rule-4 自检撤回} & \texttt{Oracle~4B} 捕获同类弧 $\mathrm{A}^-/\mathrm{A}^-$ 的 $60^\circ$ 弦自冲突，立即撤回二维解释 \\
\texttt{CE-5} & $B(0,1)$ 点云屏障 & \textbf{局部理论边界} & 表明消灭 $V_6$ 必须耦合外环开区域连通性 \\
\texttt{CE-7} & 9 段修正证人 & \textbf{局部理论边界} & 补全同类弧 $60^\circ$ 无弦律后依然存活（\texttt{Oracle~4C}），终结局部 1D 挤压法 \\
\texttt{CE-8} & 8 端点互 M-2 阻塞 & \textbf{单 $u$ 障碍已击毙} & \texttt{F11.1b+F11.4} 证单碰撞免疫与轨道 $\le 3$，单 $u$ 无法阻断 $|m(p)|\ge 2$ \\
\texttt{CE-9A/B} & 双弧 \texttt{(N3)} $V_4$ 构型 & \textbf{单圆精确前沿} & \texttt{F15.4} 零公理认证，确证 $|\Sigma_{SS}(u)|\ge 2$ 紧界并否决朴素欧拉计边法 \\
\texttt{CE-10} & 12-弧 $30^\circ$ $V_6$ 构型 & \textbf{单圆前沿 / 二维死亡} & \texttt{F15.3} 零公理认证单圆存活，但 \texttt{Oracle~9B--9C} 证其在 $0<r<2$ 内死于 $\{0,3\}$ 正三角形 $C_3$ \\
\bottomrule
\end{longtable}
\end{center}

\bibliographystyle{plain}
\bibliography{references}

\end{document}
"""

with open(TEX_PATH, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(tex_content)

print(f"Wrote formal academic paper {TEX_PATH} ({len(tex_content)} chars)")
