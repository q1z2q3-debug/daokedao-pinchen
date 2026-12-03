# -*- coding: utf-8 -*-
"""LU020《第二十回 代王 四百年》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　璽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M104 216 L178 216 L178 268 L104 268 Z" stroke-width="0.3"/>
      <path d="M112 226 L170 226 M112 234 L170 234 M112 242 L164 242" stroke-width="0.05"/>
      <path d="M104 216 L112 208 L170 208 L178 216" stroke-width="0.22"/>
      <path d="M124 208 L124 190 Q141 180 158 190 L158 208" stroke-width="0.26"/>
      <path d="M130 196 Q141 190 152 196" stroke-width="0.05"/>
      <path d="M96 272 L186 272" stroke-width="0.16"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">新印放上去　正好嵌進舊痕</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">舊痕比新印深</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只压着旧痕的玺</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">分量不在玉上　在玉后面的事上</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M304 218 L362 218 L356 268 L310 268 Z" stroke-width="0.24"/>
      <path d="M410 218 L468 218 L462 268 L416 268 Z" stroke-width="0.24"/>
      <path d="M304 224 L362 224 M310 232 L362 232 M310 240 L362 240" stroke-width="0.05"/>
      <path d="M410 226 L468 226 M416 234 L468 234 M416 242 L468 242" stroke-width="0.05"/>
      <path d="M368 210 L372 276" stroke-width="0.08"/>
      <path d="M362 218 L362 236 L356 236" stroke-width="0.12"/>
      <path d="M410 218 L410 236 L416 236" stroke-width="0.12"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">劈成兩半　一半留　一半發</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">劈的時候　營裡的人都站著看</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片劈成两半的符</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">合得上　才認人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　燈</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M576 234 Q600 222 624 234 Q600 246 576 234" stroke-width="0.26"/>
      <path d="M580 232 Q600 226 620 232" stroke-width="0.05"/>
      <path d="M600 240 L600 262" stroke-width="0.14"/>
      <path d="M582 262 Q600 256 618 262" stroke-width="0.2"/>
      <path d="M582 270 Q600 264 618 270" stroke-width="0.05"/>
      <path d="M596 212 Q600 200 604 212 Q600 220 596 212" stroke-width="0.2"/>
      <path d="M599 214 Q600 208 601 214" stroke-width="0.04"/>
      <path d="M556 250 L556 260 M670 250 L670 260" stroke-width="0.06"/>
      <path d="M556 256 Q600 258 670 256" stroke-width="0.05"/>
      <path d="M670 256 L674 258" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">燈點的位置　比平日偏一寸</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">擺燈的人換了　影子也換</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一盏摆偏一寸的灯</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">偏一寸　是因為換了人擺</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十回　名物三事：压旧痕的玺、劈成两半的符、摆偏一寸的灯
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　橋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M76 236 L204 236" stroke-width="0.3"/>
      <path d="M76 236 L76 250 M204 236 L204 250" stroke-width="0.16"/>
      <path d="M88 236 L88 250 M104 236 L104 250 M120 236 L120 250 M136 236 L136 250 M152 236 L152 250 M168 236 L168 250 M184 236 L184 250" stroke-width="0.04"/>
      <path d="M64 228 L216 228" stroke-width="0.26"/>
      <path d="M70 228 L70 240 M210 228 L210 240" stroke-width="0.05"/>
      <path d="M86 252 Q104 258 122 254 Q140 250 158 256 Q176 262 196 256" stroke-width="0.06"/>
      <path d="M84 264 Q106 270 128 266 Q150 262 172 268 Q186 272 198 268" stroke-width="0.04"/>
    </g>
    <text x="125" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">木上有紋　紋是車輪壓的</text>
    <text x="125" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">發黑的木　比新木穩</text>
    <text x="125" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一座桥两栏</text>
    <text x="125" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">穩　是因為它已經承過人</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　階</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M304 274 L468 274" stroke-width="0.26"/>
      <path d="M304 274 L304 258 L344 258 L344 274" stroke-width="0.24"/>
      <path d="M344 258 L344 242 L384 242 L384 258" stroke-width="0.24"/>
      <path d="M384 242 L384 226 L424 226 L424 242" stroke-width="0.24"/>
      <path d="M424 226 L424 210 L468 210" stroke-width="0.24"/>
      <path d="M310 262 L338 262 M350 246 L378 246 M390 230 L418 230" stroke-width="0.04"/>
      <path d="M304 266 L468 266" stroke-width="0.05"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">階是三級　一次就上到頂</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">走到第三級　腳下會停一停</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三级阶</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不多　是讓人一次上到頂</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印文</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M560 196 L676 196 L676 268 L560 268 Z" stroke-width="0.3"/>
      <path d="M568 204 L668 204 M568 260 L668 260" stroke-width="0.04"/>
      <path d="M568 224 L668 224 M568 240 L668 240 M596 204 L596 260 M632 204 L632 260" stroke-width="0.08"/>
      <path d="M578 212 L588 212 L584 218 M612 210 L622 212 M640 214 L650 212" stroke-width="0.03"/>
      <path d="M578 230 L590 230 M604 232 L618 230 M646 232 L656 230" stroke-width="0.03"/>
      <path d="M578 250 L590 250 M606 248 L618 250 M644 250 L656 248" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">字是反著刻的　壓出來才是正的</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">看的見印　看不見刻時手怎麼抖</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片新刻的印文</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">六個字　兩個是「皇帝」</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十回　義理三事：一座桥两栏、三级阶、一片新刻的印文
</div>
</div>
"""


def a():
    return page("玺符灯", "卷二 北军　第二十回　璽　符　燈", A_HTML, height=600, tip="三格：压旧痕的玺·劈半的符·摆偏的灯")


def b():
    return page("桥阶印", "卷二 北军　第二十回　橋　階　印", B_HTML, height=600, tip="三格：渭桥·三级阶·新印文")


FIGS = {"lu020-a-sanwu": a, "lu020-b-sanshi": b}
