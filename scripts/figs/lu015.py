# -*- coding: utf-8 -*-
"""LU015《第十五回 吕媭 一怒》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　繩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M88 250 Q88 214 132 212 Q178 210 180 246 Q182 274 140 276 Q96 278 88 250 Z" stroke-width="0.2"/>
      <path d="M96 250 Q96 222 134 220 Q172 218 174 248 Q176 268 140 270 Q100 272 96 250" stroke-width="0.06"/>
      <path d="M92 240 L184 240" stroke-width="0.03"/>
      <path d="M92 258 L184 258" stroke-width="0.03"/>
      <path d="M176 246 Q188 238 196 244 Q202 250 194 256 Q186 260 176 254" stroke-width="0.16"/>
      <path d="M196 244 L206 262" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">繩是麻的　粗一指</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">勒進肉　一圈　不深也不齊</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一圈没有退尽的绳痕</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">繩比人慢　天陰那一圈還在</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M306 236 L456 236 L456 270 L306 270 Z" stroke-width="0.2"/>
      <path d="M306 236 L316 228 L466 228 L456 236" stroke-width="0.12"/>
      <path d="M316 228 L466 228 L466 262 L456 270" stroke-width="0.12"/>
      <path d="M326 240 L436 240 L436 264 L326 264 Z" stroke-width="0.1"/>
      <path d="M330 244 L432 244 L432 260 L330 260 Z" stroke-width="0.04"/>
      <path d="M372 244 L392 244 L392 240 L372 240 Z" stroke-width="0.14"/>
      <path d="M376 240 Q382 232 388 240" stroke-width="0.1"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣裡有床　床是凹的</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印放進去　只露一個鈕</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只只露钮的印匣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">鈕朝上　是讓人看見它有主</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　杯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M578 250 Q618 236 658 250 L654 262 Q618 272 582 262 Z" stroke-width="0.2"/>
      <path d="M584 254 Q618 246 652 254" stroke-width="0.05"/>
      <path d="M578 250 Q568 248 566 242" stroke-width="0.14"/>
      <path d="M658 250 Q668 248 670 242" stroke-width="0.14"/>
      <path d="M582 262 Q618 270 654 262" stroke-width="0.14"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">杯子放下　不是擱　是放平</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">放平了　杯底貼席　不出聲</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只放平的杯子</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不出聲　是說完了　沒有別的意思</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　名物三事：一圈麻绳的痕、一只凹床上的印匣、一只放平不出声的杯
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　檻車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M64 262 L64 222 L188 222 L188 262" stroke-width="0.16"/>
      <path d="M80 222 L80 262 M96 222 L96 262 M112 222 L112 262 M128 222 L128 262 M144 222 L144 262 M160 222 L160 262 M176 222 L176 262" stroke-width="0.07"/>
      <path d="M60 222 L192 222" stroke-width="0.18"/>
      <path d="M64 262 L188 262" stroke-width="0.14"/>
      <path d="M186 244 L208 236" stroke-width="0.1"/>
      <path d="M214 282 L214 262" stroke-width="0.1"/>
      <path d="M196 262 Q196 244 214 244 Q232 244 232 262 Q232 280 214 280 Q196 280 196 262" stroke-width="0.16"/>
      <path d="M200 262 Q200 248 214 248 Q228 248 228 262 Q228 276 214 276 Q200 276 200 262" stroke-width="0.04"/>
      <path d="M214 262 L214 246 M199 258 L229 258 M204 250 L224 268 M224 250 L204 268" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">欄縫窄　手伸不出去</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">欄高　人站不直　只能坐</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一辆走驿道的槛车</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一日一亭　一亭一記</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　門裡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M306 262 L306 190 L352 190 L352 262" stroke-width="0.14"/>
      <path d="M412 262 L412 190 L458 190 L458 262" stroke-width="0.14"/>
      <path d="M300 186 L464 186" stroke-width="0.16"/>
      <path d="M306 262 L352 262" stroke-width="0.24"/>
      <path d="M412 262 L458 262" stroke-width="0.24"/>
      <path d="M352 192 L352 260 L392 248 L392 196 Z" stroke-width="0.1"/>
      <path d="M352 192 L392 196" stroke-width="0.06"/>
      <path d="M330 268 L436 268 M330 274 L436 274" stroke-width="0.04"/>
      <path d="M352 262 L412 262 L418 278 L346 278 Z" stroke-width="0.1"/>
      <path d="M356 266 L408 274 M364 264 L410 268 M372 262 L412 272" stroke-width="0.02"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">住在宮裡　就有一張席</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席自己在那兒　不必人遞</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一扇门里的一张席</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">管門的人　天天在門裡</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　傳</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M596 210 L646 210 L646 274 L596 274 Z" stroke-width="0.2"/>
      <path d="M596 210 L646 210" stroke-width="0.24"/>
      <path d="M600 216 L602 216 M600 224 L602 224 M600 232 L602 232 M600 240 L602 240 M600 248 L602 248 M600 256 L602 256" stroke-width="0.14"/>
      <path d="M610 222 L634 222 M610 234 L638 234 M610 246 L630 246" stroke-width="0.04"/>
      <path d="M610 258 L636 258" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">傳是一整片　只能看　不能合</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">齒六　一亭一刻　對不上不走</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块刻了六齿的传</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">數在傳上　數完　人也到了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　義理三事：一辆槛车、门里一张席、一块刻齿的传——一路的痕、站住的路、数得出的日子
</div>
</div>
"""


def a():
    return page("绳匣杯", "卷二 北军　第十五回　繩　匣　杯", A_HTML, height=600, tip="三格：一圈绳痕·一只印匣·一只放平的杯")


def b():
    return page("槛车门席传", "卷二 北军　第十五回　車　門　傳", B_HTML, height=600, tip="三格：槛车·门里一张席·刻齿的传")


FIGS = {"lu015-a-sanwu": a, "lu015-b-sanshi": b}
