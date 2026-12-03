# -*- coding: utf-8 -*-
"""LU004《第四回 萧何 素问》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　藥帖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M56 234 L114 234 L118 264 L60 264 Z" stroke-width="0.2"/>
      <path d="M56 240 L114 240" stroke-width="0.05"/>
      <path d="M88 234 L88 264" stroke-width="0.06"/>
      <path d="M146 204 L172 204" stroke-width="0.1"/>
      <path d="M146 204 Q116 244 130 282" stroke-width="0.24"/>
      <path d="M172 204 Q202 246 188 282" stroke-width="0.24"/>
      <path d="M130 282 L188 282" stroke-width="0.24"/>
      <path d="M142 199 L180 203" stroke-width="0.14"/>
      <path d="M146 202 L176 206" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一帖四味　紙舊　折痕橫三豎一</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">罐口小　瓦蓋留一道縫</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一帖一罐</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">縫不是沒蓋嚴　縫是留出來的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　碗勺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M350 232 L436 232 L424 276 L362 276 Z" stroke-width="0.24"/>
      <path d="M362 276 L360 284 L426 284 L424 276" stroke-width="0.12"/>
      <path d="M356 240 L430 240" stroke-width="0.05"/>
      <path d="M436 210 L406 236" stroke-width="0.16"/>
      <ellipse cx="400" cy="240" rx="9" ry="6" stroke-width="0.14"/>
      <ellipse cx="400" cy="240" rx="4.5" ry="2.5" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">碗內掛釉　碗底一圈不掛</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">勺木柄　一口藥要分三次咽</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一碗一勺</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不掛的那一圈　叫足</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M556 228 L604 228 L604 282 L556 282 Z" stroke-width="0.24"/>
      <path d="M556 228 L570 216 L618 216 L604 228" stroke-width="0.16"/>
      <path d="M604 228 L618 216 L618 270 L604 282" stroke-width="0.1"/>
      <path d="M576 246 L586 246 L586 258 L576 258 Z" stroke-width="0.14"/>
      <path d="M556 270 L604 270" stroke-width="0.06"/>
      <path d="M576 252 L586 252" stroke-width="0.06"/>
      <path d="M566 216 Q560 214 558 222" stroke-width="0.06"/>
      <path d="M608 216 Q614 214 616 222" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣是漆匣　扣是銅的</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一按　響一聲　蓋彈起一寸</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一口匣</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">印不能離案　蓋不能離印</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　名物三事：一帖药与一只留缝的陶罐、一只圈足碗与一支木柄勺、一口带铜扣的漆匣
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　案</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M62 232 L196 232 L204 240 L70 240 Z" stroke-width="0.24"/>
      <path d="M70 240 L70 274 M196 240 L196 274" stroke-width="0.14"/>
      <path d="M84 218 L130 218 L130 232 L84 232 Z" stroke-width="0.12"/>
      <path d="M150 216 L162 216 L162 230 L150 230 Z" stroke-width="0.12"/>
      <path d="M176 198 L180 228" stroke-width="0.1"/>
      <path d="M176 198 L177 192 L181 198" stroke-width="0.08"/>
      <path d="M74 250 Q130 232 194 244" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">冊　筆　印　詔　四樣都在</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">都在　就是都不動</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一張不動的案</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">薄灰上一道袖痕　從左到匣前</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兩服</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M304 240 L346 240 L336 268 L314 268 Z" stroke-width="0.2"/>
      <path d="M314 268 L312 274 L338 274 L336 268" stroke-width="0.08"/>
      <path d="M404 240 L446 240 L436 268 L414 268 Z" stroke-width="0.2"/>
      <path d="M414 268 L412 274 L438 274 L436 268" stroke-width="0.08"/>
      <path d="M356 236 L356 250 M368 236 L368 250 M380 236 L380 250 M392 236 L392 250" stroke-width="0.08"/>
      <path d="M350 232 L398 232" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一劑兩服　服與服隔四個時辰</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">濃的是藥　薄的是藥後面那點水</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">兩碗四刻</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一天兩碗　一天被切成兩段</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　畫一</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M542 240 L704 240" stroke-width="0.16"/>
      <path d="M542 236 L542 244 M662 236 L662 244" stroke-width="0.3"/>
      <path d="M542 240 L662 240" stroke-width="0.3"/>
      <path d="M674 240 L704 240" stroke-width="0.05"/>
      <path d="M542 258 L704 258" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">斠若畫一　一是一道線</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">線的兩頭一樣粗　後面接的是虛線</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道線</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守而勿失　不失的是這道線</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第四回　義理三事：一张四样俱全却全不动的案、一剂两服之间的四个时辰、一道两头一样粗而后面转虚的线
</div>
</div>
"""


def a():
    return page("帖罐碗勺匣", "卷一 长乐　第四回　帖　罐　匣", A_HTML, height=600, tip="三格：一帖一罐·一碗一勺·一口匣")


def b():
    return page("案两服画一", "卷一 长乐　第四回　案　兩服　畫一", B_HTML, height=600, tip="三格：一張不動的案·兩碗四刻·一道線")


FIGS = {"lu004-a-sanwu": a, "lu004-b-sanshi": b}
