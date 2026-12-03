# -*- coding: utf-8 -*-
"""LU014《第十四回 三赵 友与恢》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　石與食</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M74 236 L200 236 L206 280 L68 280 Z" stroke-width="0.22"/>
      <path d="M86 224 L180 224 L180 240 L86 240 Z" stroke-width="0.16"/>
      <path d="M86 224 Q133 216 180 224" stroke-width="0.1"/>
      <path d="M92 222 L96 212 M120 220 L120 210 M150 220 L152 210" stroke-width="0.04"/>
      <path d="M80 250 L194 250 M80 262 L194 262" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">籃盛食　蓋上有布　布上落土</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">土落在蓋上　是風帶來的</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块放了食没人取的门前石</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">石上有舊漬　漬是上一回留下的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　灰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 230 L462 230 L462 268 L300 268 Z" stroke-width="0.18"/>
      <path d="M300 236 L462 236" stroke-width="0.04"/>
      <path d="M316 246 L452 246" stroke-width="0.16"/>
      <path d="M316 256 L430 256" stroke-width="0.14"/>
      <path d="M336 240 L336 264" stroke-width="0.14"/>
      <path d="M378 240 L378 264" stroke-width="0.12"/>
      <path d="M408 240 L408 262" stroke-width="0.06"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">灰是炭灰　沒人掃　上面有指痕</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寫一橫掃一道　寫一豎掃一道</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">案上的一层灰</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">指痕是寫字的痕　不是劃的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　罐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M592 224 L620 224" stroke-width="0.24"/>
      <path d="M592 224 Q584 244 596 256" stroke-width="0.22"/>
      <path d="M620 224 Q628 244 616 256" stroke-width="0.22"/>
      <path d="M596 256 Q606 266 616 256" stroke-width="0.18"/>
      <path d="M598 266 L614 266" stroke-width="0.16"/>
      <path d="M592 224 L620 224" stroke-width="0.32"/>
      <path d="M602 234 L602 246" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">藥是苦的　盛在一只小罐裡</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">罐口有一道新漆　漆是補過的</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只口上有新漆的小罐</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不記帳的藥　就不必量</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　名物三事：一块放着篮食、盖上落土的门前石、一案没人扫的炭灰与几道指痕、一只口沿补过新漆的小药罐
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　敞門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M78 196 L78 278 M206 196 L206 278" stroke-width="0.22"/>
      <path d="M74 196 L210 196" stroke-width="0.26"/>
      <path d="M78 200 L78 276" stroke-width="0.06"/>
      <path d="M98 200 L98 276 L152 262 L152 206" stroke-width="0.12"/>
      <path d="M160 232 L160 240" stroke-width="0.06"/>
      <path d="M186 204 L186 214" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門開著　可沒有人迎</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">開著的門　比關著的難進</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一扇开着却无人迎的门</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">進去了　才知道裡面沒有人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兩劃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M294 226 L470 226 L470 260 L294 260 Z" stroke-width="0.16"/>
      <path d="M304 234 L326 234 L326 242 L304 242 Z" stroke-width="0.06"/>
      <path d="M334 234 L356 234 L356 242 L334 242 Z" stroke-width="0.06"/>
      <path d="M364 234 L386 234 L386 242 L364 242 Z" stroke-width="0.06"/>
      <path d="M394 234 L416 234 L416 242 L394 242 Z" stroke-width="0.06"/>
      <path d="M424 234 L446 234 L446 242 L424 242 Z" stroke-width="0.06"/>
      <path d="M298 230 L462 230" stroke-width="0.12"/>
      <path d="M298 250 L462 250" stroke-width="0.12"/>
      <path d="M462 227 L452 230" stroke-width="0.05"/>
      <path d="M462 247 L452 250" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩道劃　都從右往左</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">劃完　原字還在　上面多一道</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两道从右往左的划</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">日後翻册　看得見兩個</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　土壟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M544 280 L556 240 Q618 218 680 240 L692 280" stroke-width="0.24"/>
      <path d="M556 240 Q618 224 680 240" stroke-width="0.06"/>
      <path d="M558 252 Q618 234 678 252" stroke-width="0.03"/>
      <path d="M560 268 Q618 250 676 268" stroke-width="0.03"/>
      <path d="M544 280 L692 280" stroke-width="0.16"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一具棺　一塊地　一個土壟</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">壟不高　不立碑</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具不立碑的土垄</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">無處可指的墳　比有碑的難找</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　義理三事：一扇开着却无人迎、门内空着的门、一册行字上两道从右往左的划、一座不高不立碑的土垄
</div>
</div>
"""


def a():
    return page("石食灰罐", "卷二 北军　第十四回　石　灰　罐", A_HTML, height=600, tip="三格：门前石与篮食·案上灰·小药罐")


def b():
    return page("敞门两划土垄", "卷二 北军　第十四回　門　劃　壟", B_HTML, height=600, tip="三格：敞开的门·两道划·土垄")


FIGS = {"lu014-a-sanwu": a, "lu014-b-sanshi": b}
