# -*- coding: utf-8 -*-
"""LU010《第十回 王陵 面折》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　笏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M84 254 L170 232 L176 250 L90 272 Z" stroke-width="0.24"/>
      <path d="M96 262 L158 246" stroke-width="0.06"/>
      <path d="M96 268 L158 252" stroke-width="0.04"/>
      <path d="M118 266 Q126 258 134 266" stroke-width="0.1"/>
      <path d="M124 268 Q132 260 140 268" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">板狹長　握在手裡　不插腰</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">墨痕擦過三回　還剩一層</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块笏</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">板上沒寫字　握的人知道該說什麼</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　階</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M292 254 L468 254 L468 282 L292 282" stroke-width="0.22"/>
      <path d="M304 232 L456 232 L456 254 L304 254" stroke-width="0.22"/>
      <path d="M316 212 L444 212 L444 232 L316 232" stroke-width="0.22"/>
      <path d="M292 256 L468 256" stroke-width="0.04"/>
      <path d="M304 234 L456 234" stroke-width="0.04"/>
      <path d="M316 214 L444 214" stroke-width="0.04"/>
      <path d="M370 254 L370 282 M398 254 L398 282" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三重階　前沿比後沿高一分</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">站久了　知道自己腳在哪</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三重台阶的边</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">看見邊　就知道要走幾步</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M556 196 L556 282 M680 196 L680 282" stroke-width="0.24"/>
      <path d="M552 196 L684 196" stroke-width="0.26"/>
      <path d="M556 200 L618 200 L618 276 L556 276" stroke-width="0.1"/>
      <path d="M680 200 L618 200 L618 276 L680 276" stroke-width="0.1"/>
      <path d="M600 228 L640 228" stroke-width="0.16"/>
      <path d="M600 226 L600 232 M640 226 L640 232" stroke-width="0.06"/>
      <path d="M556 274 L680 274 L680 282 L556 282" stroke-width="0.16"/>
      <path d="M690 282 L690 268 M700 282 L702 262 M710 282 L708 272" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門從裡面關　閂橫在中縫上</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">外面敲　裡面聽得見　不開</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道从里关上的门</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">門軸不響　是因為十年沒人推</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　名物三事：一块握出握痕、擦过三回的笏、三重台阶各高出一分的边、一道闩横在中缝、从里面关上的门
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　句與步</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <ellipse cx="96" cy="266" rx="7" ry="4" stroke-width="0.14"/>
      <ellipse cx="140" cy="266" rx="7" ry="4" stroke-width="0.14"/>
      <path d="M150 266 L186 266" stroke-width="0.06"/>
      <path d="M194 244 L194 276" stroke-width="0.24"/>
      <path d="M186 250 L186 270" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩步之內出得來　是位子靠前</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第二步輕　因為第二步要說話</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一句与两步</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">說完不退　話才立得住</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兩句</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 234 L462 234" stroke-width="0.2"/>
      <path d="M300 230 L300 238 M462 230 L462 238" stroke-width="0.06"/>
      <path d="M322 262 L442 262" stroke-width="0.2"/>
      <path d="M322 258 L322 266 M442 258 L442 266" stroke-width="0.06"/>
      <path d="M380 244 L380 252" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上句「非約也」　下句「無所不可」</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">並排放著　不判誰對</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两条并排的话</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">長短不一　落在地上卻一樣重</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　十年</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M574 186 L574 274 M682 186 L682 274" stroke-width="0.22"/>
      <path d="M570 186 L686 186" stroke-width="0.24"/>
      <path d="M574 190 L628 190 L628 270 L574 270" stroke-width="0.1"/>
      <path d="M682 190 L628 190 L628 270 L682 270" stroke-width="0.1"/>
      <path d="M566 198 L566 210 M690 198 L690 210" stroke-width="0.14"/>
      <path d="M574 272 L682 272" stroke-width="0.08"/>
      <path d="M556 282 L560 266 M548 282 L554 272 M700 282 L696 268 M712 282 L706 270" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門關十年　檻上的凹沒有再深</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">草到了門檻　過不來</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">门关了十年</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十年而卒　史只三個字</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　義理三事：两枚靴印与它前面的一句话、一长一短并排的两句、一扇门轴不响门缝长草的门
</div>
</div>
"""


def a():
    return page("笏阶门", "卷一 长乐　第十回　笏　階　門", A_HTML, height=600, tip="三格：一块笏·三重台阶·一道从里关上的门")


def b():
    return page("句步二句年", "卷一 长乐　第十回　句　並　年", B_HTML, height=600, tip="三格：一句与两步·两条并排的话·门关十年")


FIGS = {"lu010-a-sanwu": a, "lu010-b-sanshi": b}
