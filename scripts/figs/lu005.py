# -*- coding: utf-8 -*-
"""LU005《第五回 参 一遵何约束》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　印床</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M70 250 L170 250 L170 282 L70 282 Z" stroke-width="0.24"/>
      <path d="M70 250 L86 236 L186 236 L170 250" stroke-width="0.16"/>
      <ellipse cx="120" cy="241" rx="18" ry="5" stroke-width="0.08"/>
      <path d="M104 230 L136 230 L136 244 L104 244 Z" stroke-width="0.24"/>
      <path d="M104 230 L112 224 L144 224 L136 230" stroke-width="0.14"/>
      <path d="M112 224 L112 230 M144 224 L144 230" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印有床　方木挖一淺窩</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">窩比印面大一分　放下去不蹭邊</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一印一床</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兩手托著　印面朝上　不在案上推</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漆樽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <ellipse cx="372" cy="222" rx="34" ry="10" stroke-width="0.2"/>
      <path d="M338 222 Q332 258 352 264" stroke-width="0.24"/>
      <path d="M406 222 Q412 258 392 264" stroke-width="0.24"/>
      <path d="M352 264 L392 264" stroke-width="0.24"/>
      <ellipse cx="372" cy="224" rx="26" ry="7" stroke-width="0.05"/>
      <path d="M430 240 L462 240 L458 262 L434 262 Z" stroke-width="0.18"/>
      <path d="M434 262 L433 267 L459 267 L458 262" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">樽口大　腹淺　一眼看見剩多少</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">碗小　一口一碗　舉碗齊眉</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一樽一碗</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收時不洗樽　洗了頭一碗有水味</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　板</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M540 214 L628 232 L626 238 L538 220 Z" stroke-width="0.16"/>
      <path d="M540 222 L628 240 L626 246 L538 228 Z" stroke-width="0.16"/>
      <path d="M540 230 L628 248 L626 254 L538 236 Z" stroke-width="0.16"/>
      <path d="M540 238 L628 256 L626 262 L538 244 Z" stroke-width="0.16"/>
      <path d="M540 246 L628 264 L626 270 L538 252 Z" stroke-width="0.16"/>
      <path d="M612 230 L620 224 M612 238 L620 232" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">板五片一束　一束打下去聲是悶的</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">二百是數不是力　數到二百手換三次</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一束五片</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">悶　是因為板與板之間有空</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　名物三事：一只带浅窝的印床与一方印、一只口大腹浅的漆樽与一只小碗、一束五片竹板
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　四架</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M62 282 L62 176 M220 282 L220 176" stroke-width="0.2"/>
      <path d="M62 176 L220 176 M62 206 L220 206 M62 236 L220 236 M62 266 L220 266" stroke-width="0.16"/>
      <path d="M78 182 L128 182 L128 200 L78 200 Z" stroke-width="0.06"/>
      <path d="M70 212 L120 212 L120 230 L70 230 Z" stroke-width="0.06"/>
      <path d="M70 242 L120 242 L120 260 L70 260 Z" stroke-width="0.06"/>
      <path d="M70 272 L120 272 L120 280 L70 280" stroke-width="0.04"/>
      <path d="M150 184 L206 196" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四層　新的一冊放後面</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">最上一層留一格空著</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一架四層</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">空是留出來的　下一冊才放得進去</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　樽紋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <ellipse cx="380" cy="238" rx="52" ry="20" stroke-width="0.24"/>
      <ellipse cx="380" cy="238" rx="40" ry="15" stroke-width="0.1"/>
      <ellipse cx="380" cy="238" rx="29" ry="11" stroke-width="0.1"/>
      <ellipse cx="380" cy="238" rx="18" ry="7" stroke-width="0.1"/>
      <path d="M380 218 L380 258" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一碗一道紋　紋一層壓一層</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">到晚上分不清　分不清就該收了</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">紋壓紋</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一巡一輪　一輪一遍</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　一遵</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M536 252 L588 252 M598 252 L650 252 M660 252 L712 252" stroke-width="0.06"/>
      <path d="M536 240 L712 240" stroke-width="0.3"/>
      <path d="M536 240 L536 234 M712 240 L712 234" stroke-width="0.14"/>
      <path d="M570 262 L678 262" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">舊線在下面　新墨照著它走</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">走一遍　線就落在原來的地方</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一遵</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不改　不是沒本事改</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　義理三事：一架四层而空着一格的册架、一只被碗沿一层层压出纹的漆樽、一条照旧线走的新墨
</div>
</div>
"""


def a():
    return page("印床漆樽板", "卷一 长乐　第五回　印　樽　板", A_HTML, height=600, tip="三格：一印一床·一樽一碗·一束五片")


def b():
    return page("架纹一遵", "卷一 长乐　第五回　架　紋　遵", B_HTML, height=600, tip="三格：一架四层·紋压紋·一遵")


FIGS = {"lu005-a-sanwu": a, "lu005-b-sanshi": b}
