# -*- coding: utf-8 -*-
"""LU002《第二回 永巷 髡钳》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　髡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M98 214 L166 214" stroke-width="0.14"/>
      <path d="M98 214 L94 210 M166 214 L172 212 L172 218 L166 214" stroke-width="0.1"/>
      <path d="M108 232 L152 232" stroke-width="0.12"/>
      <path d="M150 230 L156 234 L150 236" stroke-width="0.08"/>
      <path d="M112 256 Q118 272 110 282" stroke-width="0.1"/>
      <path d="M124 252 Q130 270 122 282" stroke-width="0.1"/>
      <path d="M136 252 Q142 268 134 282" stroke-width="0.1"/>
      <path d="M148 254 Q152 270 146 282" stroke-width="0.1"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">髡是剃　不是剪</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">剃是貼著頭皮走</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">簪　笄　與一束髮</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">捏在手裡　還有一點溫</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鉗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M344 226 L352 206 L408 206 L416 226 L412 262 L404 274 L356 274 L348 262 Z" stroke-width="0.24"/>
      <path d="M354 226 L362 216 L398 216 L406 226 L402 254 L396 264 L364 264 L358 254 Z" stroke-width="0.08"/>
      <circle cx="380" cy="212" r="3" stroke-width="0.08"/>
      <circle cx="366" cy="244" r="2.5" stroke-width="0.06"/>
      <circle cx="394" cy="244" r="2.5" stroke-width="0.06"/>
      <path d="M380 206 L380 196" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鉗是兩半　合在頸後</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">扣是鉚的　取上下來要用錾子</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一圈鐵</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">低頭的時候　先碰到鎖骨</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　赭</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M596 212 L656 212 L660 234 L656 274 L596 274 L592 234 Z" stroke-width="0.24"/>
      <path d="M596 212 L548 212 L544 230 L596 230" stroke-width="0.16"/>
      <path d="M656 212 L704 212 L708 230 L656 230" stroke-width="0.16"/>
      <path d="M610 194 L626 212 L640 194" stroke-width="0.14"/>
      <path d="M600 244 L652 244 M600 256 L652 256" stroke-width="0.05"/>
      <path d="M602 236 L616 250 M618 236 L632 250 M634 236 L648 250" stroke-width="0.03"/>
      <path d="M596 280 L604 288 M610 280 L616 288 M626 280 L632 288 M640 280 L646 288" stroke-width="0.06"/>
      <path d="M552 288 L580 288" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">赭是赤土　煮一個時辰　晾乾</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">暗紅裡有一點黃　洗的時候水是紅的</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件赭衣</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">領口磨頸　三日一道紅</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　名物三事：一支玉簪一支短笄与一束落发、一圈两半合的铁钳、一件赤土染的赭衣
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　巷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M84 282 L124 176 M202 282 L170 176" stroke-width="0.24"/>
      <path d="M124 176 L170 176" stroke-width="0.12"/>
      <path d="M126 176 L126 214 M168 176 L168 214" stroke-width="0.1"/>
      <path d="M126 200 L168 200" stroke-width="0.05"/>
      <path d="M84 282 L84 268 M202 282 L202 268" stroke-width="0.08"/>
      <path d="M96 268 L118 184 M190 268 L176 184" stroke-width="0.06"/>
      <path d="M130 268 L136 268 M146 268 L152 268" stroke-width="0.05"/>
      <path d="M137 268 L143 190" stroke-width="0.04"/>
      <path d="M132 196 L152 196 M132 204 L152 204" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">永巷　兩頭各有一道門</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">巷中間一道水溝　石縫裡長著青苔</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一條巷</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一個地方的名字　比住在這裡的人活得久</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　三反</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <path d="M304 200 L336 200 L356 214 M356 214 L336 228 L304 228" stroke-width="0.16"/>
      <path d="M304 236 L336 236 L368 250 M368 250 L336 264 L304 264" stroke-width="0.16"/>
      <path d="M304 272 L336 272 L388 282" stroke-width="0.12"/>
      <path d="M396 196 L424 196 L424 216 L396 216 Z" stroke-width="0.14"/>
      <path d="M400 200 L420 200 M400 206 L414 206" stroke-width="0.04"/>
      <path d="M396 216 L400 222 M404 216 L408 222 M412 216 L416 222 M420 216 L424 222" stroke-width="0.06"/>
      <path d="M396 232 L424 232 L424 252 L396 252 Z" stroke-width="0.14"/>
      <path d="M400 236 L420 236 M400 242 L414 242" stroke-width="0.04"/>
      <path d="M396 252 L400 258 M404 252 L408 258 M412 252 L416 258 M420 252 L424 258" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">使者三反　三次走同一條路</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">同一個符　換三匹馬</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三去三回</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">走三遍　路上的人就認得了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　無間</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M548 232 L606 232 L606 258 L548 258 Z" stroke-width="0.18"/>
      <path d="M610 232 L668 232 L668 258 L610 258 Z" stroke-width="0.18"/>
      <path d="M548 246 L606 246 M610 246 L668 246" stroke-width="0.05"/>
      <circle cx="566" cy="268" r="9" stroke-width="0.1"/>
      <circle cx="588" cy="268" r="9" stroke-width="0.1"/>
      <circle cx="628" cy="268" r="9" stroke-width="0.1"/>
      <circle cx="650" cy="268" r="9" stroke-width="0.1"/>
      <path d="M566 268 L566 278 M566 268 L560 274" stroke-width="0.04"/>
      <path d="M650 268 L650 278 M650 268 L656 274" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">同坐一車　同食一案</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">中間没有縫　别人插不進手</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">兩車相貼</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">間是縫　縫可以是一刻鐘　也可以是一次轉身</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二回　義理三事：一条两头有门的长巷、三次往返的路与两枚符、两辆贴在一起的车
</div>
</div>
"""


def a():
    return page("髡钳赭", "卷一 长乐　第二回　髡　鉗　赭", A_HTML, height=600, tip="三格：刀與一團髮·一圈鐵·一件赭衣")


def b():
    return page("巷三反无间", "卷一 长乐　第二回　巷　三反　無間", B_HTML, height=600, tip="三格：一條巷·三去三回·兩車相貼")


FIGS = {"lu002-a-sanwu": a, "lu002-b-sanshi": b}
