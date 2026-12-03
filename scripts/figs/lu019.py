# -*- coding: utf-8 -*-
"""LU019《第十九回 北军 左袒》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M126 178 L126 274 M156 178 L156 274" stroke-width="0.3"/>
      <path d="M126 178 Q141 172 156 178" stroke-width="0.3"/>
      <path d="M126 274 Q141 280 156 274" stroke-width="0.3"/>
      <path d="M124 214 Q141 208 158 214" stroke-width="0.34"/>
      <path d="M124 220 Q141 214 158 220" stroke-width="0.3"/>
      <path d="M124 248 Q141 242 158 248" stroke-width="0.34"/>
      <path d="M124 254 Q141 248 158 254" stroke-width="0.3"/>
      <path d="M132 186 L132 206 M150 186 L150 206 M132 228 L132 240 M150 228 L150 240" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">節是一段竹　一節一節摸得出來</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">摸得出來的東西　閉著眼也認得</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一节竹节</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">節不是兵　節是一件東西</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M306 216 L362 216 L362 264 L306 264 Z" stroke-width="0.24"/>
      <path d="M406 214 L462 214 L462 262 L406 262 Z" stroke-width="0.24"/>
      <path d="M362 224 L370 224 L370 232 L362 232" stroke-width="0.2"/>
      <path d="M406 234 L398 234 L398 242 L406 242" stroke-width="0.2"/>
      <path d="M362 250 L370 250 L370 258 L362 258" stroke-width="0.2"/>
      <path d="M406 244 L414 244 L414 252 L406 252" stroke-width="0.2"/>
      <path d="M320 228 L346 228 M320 236 L342 236 M320 244 L338 244" stroke-width="0.05"/>
      <path d="M420 226 L446 226 M420 234 L442 234 M420 242 L434 242" stroke-width="0.05"/>
      <path d="M382 212 L382 268" stroke-width="0.04"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩半合　才成一句</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不合的符　是一塊銅</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两半合不上的符</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">齒錯著　誰也不認誰</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　袖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M578 198 Q600 190 620 198 L628 236 Q630 250 618 254 L592 254 Q578 252 578 238 Z" stroke-width="0.26"/>
      <path d="M578 198 Q592 206 606 202 Q620 198 628 204" stroke-width="0.12"/>
      <path d="M580 216 Q604 226 626 216" stroke-width="0.18"/>
      <path d="M582 226 Q604 236 624 226" stroke-width="0.12"/>
      <path d="M590 250 Q578 262 592 270 Q606 276 614 266" stroke-width="0.22"/>
      <path d="M592 258 Q584 264 592 268" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">袖褪到肘　肘最不好遮</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">所以露臂的人　都把手垂著</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只褪到肘的袖</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">空袖裡　什麼也沒有</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十九回　名物三事：一段竹节、两半不合的符、一只褪下的袖
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M78 274 L78 190 M172 274 L172 190" stroke-width="0.3"/>
      <path d="M70 184 L180 184" stroke-width="0.32"/>
      <path d="M78 274 L172 274" stroke-width="0.26"/>
      <path d="M96 190 L96 274 M154 190 L154 274" stroke-width="0.06"/>
      <path d="M78 232 L172 232" stroke-width="0.14"/>
      <path d="M112 220 L140 220 L140 244 L112 244 Z" stroke-width="0.24"/>
      <path d="M116 225 L132 225 M116 230 L128 230 M116 238 L122 238" stroke-width="0.04"/>
      <path d="M112 220 L106 214 M140 244 L146 250" stroke-width="0.06"/>
    </g>
    <text x="125" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">封是新的　裡頭換了人</text>
    <text x="125" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寫了再封　就改不了</text>
    <text x="125" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">门上一片新封</text>
    <text x="125" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">改不了的字　比話硬</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　草</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M296 262 L302 254 M306 262 L314 252 M318 262 L326 254 M330 262 L338 253 M342 262 L350 254 M354 262 L362 253 M366 262 L374 254 M378 262 L386 253 M390 262 L398 254 M402 262 L410 253 M414 262 L422 254 M426 262 L434 253 M438 262 L446 254 M450 262 L458 256" stroke-width="0.18"/>
      <path d="M296 272 L462 272" stroke-width="0.1"/>
      <path d="M300 260 L306 250 M322 259 L328 249 M344 259 L350 249 M366 259 L372 249 M388 259 L394 249 M410 259 L416 249 M432 259 L438 250" stroke-width="0.07"/>
      <path d="M296 280 L462 280" stroke-width="0.04"/>
      <path d="M310 272 L310 282 M344 272 L344 282 M378 272 L378 282 M412 272 L412 282 M446 272 L446 282" stroke-width="0.05"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">草被踩倒了　過幾日又立起來</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">立起來的　比別處短半寸</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">营后一片踩倒的草</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">站過的地方　自己記得</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　冊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M566 176 L612 172 L614 274 L568 278 Z" stroke-width="0.26"/>
      <path d="M610 172 L656 176 L658 278 L612 274 Z" stroke-width="0.26"/>
      <path d="M566 176 L610 172 L656 176" stroke-width="0.12"/>
      <path d="M574 196 L604 194 M574 208 L604 206 M574 232 L604 230 M574 246 L604 244" stroke-width="0.06"/>
      <path d="M618 194 L648 196 M618 208 L648 210 M618 246 L648 248" stroke-width="0.06"/>
      <path d="M574 217 L580 216 L584 218 L590 216" stroke-width="0.03"/>
      <path d="M618 216 L624 215 L628 217 L634 215" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寫冊的人　把「皆」寫得比別字小</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">知道而不改　是寫冊人的分寸</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">册上一个写得小的字</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一個字　比一萬個人重</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十九回　義理三事：一片新封、一片踩倒的草、册上一个写得小的字
</div>
</div>
"""


def a():
    return page("节符袖", "卷二 北军　第十九回　節　符　袖", A_HTML, height=600, tip="三格：一段竹节·两半不合的符·一只褪下的袖")


def b():
    return page("封草册", "卷二 北军　第十九回　封　草　冊", B_HTML, height=600, tip="三格：新封·踩倒的草·册上小字")


FIGS = {"lu019-a-sanwu": a, "lu019-b-sanshi": b}
