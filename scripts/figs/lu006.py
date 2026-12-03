# -*- coding: utf-8 -*-
"""LU006《第六回 孝惠 自汙》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　扣杯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M80 244 L140 244" stroke-width="0.2"/>
      <path d="M80 244 L68 282" stroke-width="0.24"/>
      <path d="M140 244 L152 282" stroke-width="0.24"/>
      <path d="M62 270 L72 266 L72 274 L62 278 Z" stroke-width="0.12"/>
      <path d="M158 270 L148 266 L148 274 L158 278 Z" stroke-width="0.12"/>
      <path d="M110 246 L110 280" stroke-width="0.05"/>
      <path d="M174 282 L214 282" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">漆耳杯　兩耳扣指　杯不倒</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">喝過的倒扣在案上　不再有人倒</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只扣杯</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">扣得多　案就成了一個數</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　瑟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M316 252 L456 252 L456 276 L316 276 Z" stroke-width="0.24"/>
      <path d="M316 252 L326 240 L466 240 L456 252" stroke-width="0.16"/>
      <path d="M332 245 L458 243" stroke-width="0.05"/>
      <path d="M332 248 L390 247" stroke-width="0.05"/>
      <path d="M400 247 L458 246" stroke-width="0.05"/>
      <path d="M332 251 L458 249" stroke-width="0.05"/>
      <path d="M394 244 L396 250 M398 244 L400 250" stroke-width="0.12"/>
      <path d="M360 244 L363 242 L363 246 Z" stroke-width="0.06"/>
      <path d="M420 246 L423 244 L423 248 Z" stroke-width="0.06"/>
      <path d="M332 276 L332 282 M340 276 L340 282 M432 276 L432 282 M440 276 L440 282" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">瑟二十五弦　弦是絲　不彈就澀</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第三弦斷過　斷了不換</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一把斷弦</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">斷了一處靜　靜裡人容易聽見自己</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　席卷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M566 214 L676 214 L676 282 L566 282" stroke-width="0.24"/>
      <ellipse cx="676" cy="248" rx="12" ry="34" stroke-width="0.16"/>
      <ellipse cx="676" cy="248" rx="6" ry="20" stroke-width="0.06"/>
      <path d="M582 214 Q578 248 582 282" stroke-width="0.12"/>
      <path d="M616 214 Q612 248 616 282" stroke-width="0.12"/>
      <path d="M650 214 Q646 248 650 282" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席卷起來　繩繞三道</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">繞到第三道　席就不再鋪開</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一卷席</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">卷起來　是讓人看見它卷著</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　名物三事：一只倒扣的漆耳杯、一把断了一弦的瑟、一卷绕了三道绳的席
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　不啟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M76 236 L156 236 L156 282 L76 282 Z" stroke-width="0.24"/>
      <path d="M76 236 L88 226 L168 226 L156 236" stroke-width="0.16"/>
      <path d="M108 254 L124 254 L124 268 L108 268 Z" stroke-width="0.14"/>
      <path d="M114 260 L118 260" stroke-width="0.06"/>
      <path d="M76 262 L156 262" stroke-width="0.1"/>
      <path d="M76 250 L156 250" stroke-width="0.1"/>
      <path d="M84 228 Q80 240 82 254" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣上有鎖孔　孔裡沒有鑰匙</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">空孔比鎖著更像關上的門</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚不啟的印</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不啟　是有鑰匙的人不來要</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　階奏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 282 L300 262 L306 262 L306 282" stroke-width="0.16"/>
      <path d="M306 262 L470 262 L470 282" stroke-width="0.16"/>
      <path d="M306 250 L470 250" stroke-width="0.06"/>
      <path d="M322 240 L446 240 L446 250 L322 250 Z" stroke-width="0.18"/>
      <path d="M330 228 L438 228 L438 240 L330 240 Z" stroke-width="0.18"/>
      <path d="M338 216 L430 216 L430 228 L338 228 Z" stroke-width="0.18"/>
      <path d="M340 236 L434 236" stroke-width="0.04"/>
      <path d="M348 246 L438 246" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">奏堆在階上　堆到第三層才有人收</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">收了往上遞　上面也只放著</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三層奏</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">壓得實　貓過去了也沒倒</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　跪痕</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M540 232 L708 232 L708 272 L540 272 Z" stroke-width="0.1"/>
      <path d="M600 258 Q612 250 624 258" stroke-width="0.16"/>
      <path d="M592 264 L632 264" stroke-width="0.05"/>
      <path d="M552 240 L696 240" stroke-width="0.04"/>
      <path d="M552 250 L696 250" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">位子上有一層薄灰</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">跪過的地方　灰薄</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一處跪痕</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">跪痕比話耐用　誰路過都看見</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　義理三事：一枚钥匙不在手里的印匣、一阶堆到三层而无人取走的奏、一层薄灰上的一处跪痕
</div>
</div>
"""


def a():
    return page("扣杯瑟席", "卷一 长乐　第六回　杯　瑟　席", A_HTML, height=600, tip="三格：一只扣杯·一把断弦·一卷席")


def b():
    return page("不启阶痕", "卷一 长乐　第六回　啟　階　痕", B_HTML, height=600, tip="三格：一枚不启·三层奏·一處跪痕")


FIGS = {"lu006-a-sanwu": a, "lu006-b-sanshi": b}
