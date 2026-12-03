# -*- coding: utf-8 -*-
"""LU016《第十六回 病 北军南军》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　龜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M100 276 Q88 244 96 214 Q104 190 141 186 Q178 190 186 214 Q194 244 182 276 Z" stroke-width="0.18"/>
      <path d="M141 186 L141 276" stroke-width="0.06"/>
      <path d="M96 212 Q141 202 186 212" stroke-width="0.08"/>
      <path d="M100 240 Q141 230 182 240" stroke-width="0.08"/>
      <path d="M104 262 Q141 254 178 262" stroke-width="0.07"/>
      <path d="M118 204 L122 240 M164 204 L160 240" stroke-width="0.05"/>
      <path d="M136 214 L134 222 L138 226 L134 232 L138 238 L134 244" stroke-width="0.22"/>
      <path d="M120 248 L112 254 L118 260 L110 266" stroke-width="0.16"/>
      <path d="M158 218 L170 208" stroke-width="0.18"/>
      <path d="M160 244 L172 252" stroke-width="0.14"/>
      <path d="M126 262 Q130 266 134 262" stroke-width="0.2"/>
      <path d="M126 268 L126 274 M132 268 L132 274" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鑽一處　灼一回　裂有走向</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">橫　斜　直　看走向　不看深淺</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片灼过的龟甲</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">裂有走向　看的人只看走向</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M292 220 L292 258 L352 258 L352 250 L344 250 L344 242 L352 242 L352 234 L344 234 L344 226 L352 226 L352 220 Z" stroke-width="0.18"/>
      <path d="M358 220 L358 226 L366 226 L366 234 L358 234 L358 242 L366 242 L366 250 L358 250 L358 258 L418 258 L418 220 Z" stroke-width="0.18"/>
      <path d="M300 236 L342 236 M368 236 L410 236" stroke-width="0.03"/>
      <path d="M304 246 L318 246 M372 246 L386 246" stroke-width="0.03"/>
      <path d="M352 238 L358 238 M355 232 L355 244" stroke-width="0.05"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一半在宮　一半在營</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">合上了　才是一個</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两半合得上的虎符</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">分開的兩半　各自是廢物</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M544 246 L600 246 L600 274 L544 274 Z" stroke-width="0.2"/>
      <path d="M552 250 L592 250 L592 270 L552 270 Z" stroke-width="0.05"/>
      <path d="M556 258 L588 258 M556 262 L580 262 M556 266 L584 266" stroke-width="0.03"/>
      <path d="M566 246 L566 240 L578 240 L578 246" stroke-width="0.12"/>
      <path d="M570 240 Q572 234 576 234 Q580 234 579 240" stroke-width="0.08"/>
      <path d="M572 274 Q566 288 574 300" stroke-width="0.04"/>
      <path d="M624 240 L688 240 L688 274 L624 274 Z" stroke-width="0.2"/>
      <path d="M632 244 L680 244 L680 270 L632 270 Z" stroke-width="0.05"/>
      <path d="M634 252 L678 252 L678 258 L634 258 Z" stroke-width="0.03"/>
      <path d="M648 240 L648 234 L664 234 L664 240" stroke-width="0.12"/>
      <path d="M652 234 Q656 228 660 234" stroke-width="0.08"/>
      <path d="M692 274 Q700 290 692 302" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印是給人的　符是給門的</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一枚大　一枚小　小的壓封泥</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两枚并置的将印</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">大的是官印　小的是封泥印</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　名物三事：一片灼过的龟甲、两半合得上的虎符、两枚并置的印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　牆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M56 240 L226 240 L226 258 L56 258 Z" stroke-width="0.14"/>
      <path d="M60 244 L222 244 M60 250 L222 250 M72 240 L72 258 M104 240 L104 258 M136 240 L136 258 M168 240 L168 258 M200 240 L200 258" stroke-width="0.03"/>
      <path d="M104 262 L104 276 M176 262 L176 276" stroke-width="0.06"/>
      <path d="M78 278 Q78 270 90 270 L94 270 Q94 278 90 278 Z" stroke-width="0.1"/>
      <path d="M86 270 L86 264" stroke-width="0.06"/>
      <path d="M80 264 L92 264" stroke-width="0.05"/>
      <path d="M86 262 Q88 256 90 262" stroke-width="0.08"/>
      <path d="M162 278 Q162 270 174 270 L178 270 Q178 278 174 278 Z" stroke-width="0.1"/>
      <path d="M170 270 L170 264" stroke-width="0.06"/>
      <path d="M164 264 L176 264" stroke-width="0.05"/>
      <path d="M170 262 Q172 256 174 262" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩處的燈都在門內</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">各照自己那一處門</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道墙隔开的两盏灯</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">隔着牆　才不敢各自走</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　櫃</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 228 L444 228 L444 274 L300 274 Z" stroke-width="0.2"/>
      <path d="M300 228 L310 220 L454 220 L444 228" stroke-width="0.08"/>
      <path d="M300 250 L444 250" stroke-width="0.1"/>
      <path d="M364 246 L380 246 L380 264 L364 264 Z" stroke-width="0.12"/>
      <path d="M370 254 L374 254" stroke-width="0.05"/>
      <path d="M372 246 L372 240 Q368 234 372 230" stroke-width="0.05"/>
      <path d="M456 276 L456 250 L470 250 L470 256 L462 256 L462 262 L470 262 L470 276" stroke-width="0.12"/>
      <path d="M470 264 L478 264 L478 268 L472 268 L472 272 L478 272" stroke-width="0.1"/>
      <path d="M470 258 L476 258" stroke-width="0.04"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">櫃有鎖　鎖有鑰</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鑰不在帶兵的人手裡</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只上了锁的柜</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">帶兵的人　最想開這只櫃</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M596 196 L648 196 L648 272 L596 272 Z" stroke-width="0.18"/>
      <path d="M604 206 L640 206 M604 214 L636 214 M604 222 L642 222 M604 230 L632 230 M604 238 L640 238 M604 246 L634 246" stroke-width="0.03"/>
      <path d="M596 262 L648 262" stroke-width="0.06"/>
      <path d="M600 254 L600 266 M610 254 L610 266" stroke-width="0.04"/>
      <path d="M604 200 L640 200 L640 216 L604 216 Z" stroke-width="0.1"/>
      <path d="M608 204 L636 204 M608 208 L630 208 M608 212 L634 212" stroke-width="0.02"/>
      <path d="M600 202 L600 214 M606 200 L606 216" stroke-width="0.05"/>
      <path d="M644 202 L650 196 M604 202 L598 196" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">簡寫好　要封　封用泥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泥壓在繩結上　再壓印</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片封了泥的简</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">歪的印　才看得出是手壓的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　義理三事：一道墙与两盏灯、一只上锁的柜、一片封泥的简
</div>
</div>
"""


def a():
    return page("龟符印", "卷二 北军　第十六回　龜　符　印", A_HTML, height=600, tip="三格：灼过的龟甲·两半虎符·两枚印")


def b():
    return page("墙柜简", "卷二 北军　第十六回　牆　櫃　簡", B_HTML, height=600, tip="三格：墙与两盏灯·上锁的柜·封泥的简")


FIGS = {"lu016-a-sanwu": a, "lu016-b-sanshi": b}
