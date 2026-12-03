# -*- coding: utf-8 -*-
"""LU012《第十二回 醇酒 辟阳》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　布與案</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M60 232 L196 232 L196 262 L60 262 Z" stroke-width="0.2"/>
      <path d="M72 244 L184 244 M72 252 L184 252 M72 260 L184 260" stroke-width="0.1"/>
      <path d="M78 240 L178 240" stroke-width="0.05"/>
      <path d="M200 240 L228 240 L228 276 L200 276" stroke-width="0.08"/>
      <path d="M204 262 Q212 268 222 266" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">布疊三折　放在案左下角</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三折對著案上那道舊水痕</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块擦案的布</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">粗麻不吸水　擦一遍就乾</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　樽</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 232 L352 232" stroke-width="0.22"/>
      <path d="M300 232 Q292 254 306 262" stroke-width="0.2"/>
      <path d="M352 232 Q360 254 346 262" stroke-width="0.2"/>
      <path d="M306 262 L346 262" stroke-width="0.18"/>
      <path d="M312 262 L312 274 M340 262 L340 274" stroke-width="0.12"/>
      <path d="M310 274 L342 274" stroke-width="0.16"/>
      <path d="M318 240 L334 258" stroke-width="0.05"/>
      <path d="M322 244 L330 252" stroke-width="0.03"/>
      <path d="M374 242 L430 268" stroke-width="0.14"/>
      <path d="M374 242 L368 238" stroke-width="0.08"/>
      <ellipse cx="434" cy="270" rx="8" ry="5" stroke-width="0.12"/>
    </g>
    <text x="360" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">樽腹一道舊裂　用漆補過</text>
    <text x="360" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">木勺一升　一勺落一寸</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只旧樽与木勺</text>
  </g>
  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M548 218 L664 218 L664 278 L548 278 Z" stroke-width="0.2"/>
      <path d="M548 218 Q542 218 542 224 Q542 230 548 230" stroke-width="0.1"/>
      <path d="M560 230 L652 230 M560 240 L652 240 M560 250 L652 250 M560 260 L652 260 M560 270 L652 270" stroke-width="0.08"/>
      <path d="M606 230 L606 277" stroke-width="0.05"/>
      <path d="M566 234 L598 234 M614 234 L646 234" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一冊一人一行　名、職、時、往</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四樣少一樣　人就在門口等</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一册出入名籍</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夜裡另用一冊　以朱不以墨</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　名物三事：一块叠成三折、对着案角旧水痕放着的擦案布、一只补过裂纹的旧樽与一柄木勺、一册一人一行的出入名籍
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　空案</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M58 240 L186 240 L186 256 L58 256 Z" stroke-width="0.2"/>
      <path d="M70 256 L70 274 M174 256 L174 274" stroke-width="0.12"/>
      <path d="M198 250 L198 274" stroke-width="0.14"/>
      <path d="M190 274 L206 274" stroke-width="0.16"/>
      <path d="M192 246 Q198 240 204 246" stroke-width="0.1"/>
      <path d="M212 240 L222 246 M212 250 L222 256 M212 260 L222 266" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">案上沒有奏　光只照得到案</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">燈不能滅　滅了人以為這一處散了</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一张空案与一盏灯</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">照在空處的光　看著浪費</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　半杯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M330 232 L410 232" stroke-width="0.2"/>
      <path d="M330 232 Q320 252 336 262" stroke-width="0.18"/>
      <path d="M410 232 Q420 252 404 262" stroke-width="0.18"/>
      <path d="M336 262 L404 262" stroke-width="0.16"/>
      <path d="M336 248 L404 248" stroke-width="0.06"/>
      <path d="M324 236 L318 244" stroke-width="0.1"/>
      <path d="M416 236 L422 244" stroke-width="0.1"/>
      <path d="M344 262 L344 272 M396 262 L396 272" stroke-width="0.1"/>
    </g>
    <text x="370" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">杯不空不滿　坐得久　也不顯眼</text>
    <text x="370" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">剩的那一點　第二天倒掉</text>
    <text x="370" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">半杯酒</text>
    <text x="370" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">慢到別人以為他一直在喝</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　無名</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M536 226 L710 226 L710 250 L536 250 Z" stroke-width="0.16"/>
      <path d="M556 232 L580 232 L580 240 L556 240 Z" stroke-width="0.06"/>
      <path d="M588 232 L612 232 L612 240 L588 240 Z" stroke-width="0.06"/>
      <path d="M620 232 L644 232 L644 240 L620 240 Z" stroke-width="0.06"/>
      <path d="M652 232 L676 232 L676 240 L652 240 Z" stroke-width="0.06"/>
      <path d="M684 232 L704 232 L704 240 L684 240 Z" stroke-width="0.06"/>
      <path d="M536 258 L710 258 L710 274 L536 274 Z" stroke-width="0.1"/>
      <path d="M556 264 L580 264 M588 264 L612 264 M620 264 L644 264" stroke-width="0.05"/>
      <path d="M652 264 L676 264" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上行列行　下行只寫「開兩回」</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩回後面　沒有名</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一行没有名的门籍</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">留白的地方　誰都可以填　誰都不敢填</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　義理三事：一张没有奏、只被一盏灯照着的空案、一只满到一半的耳杯、一行写了数目却空着名字的门籍
</div>
</div>
"""


def a():
    return page("擦案布旧樽籍", "卷二 北军　第十二回　布　樽　籍", A_HTML, height=600, tip="三格：擦案布·旧樽与勺·出入名籍")


def b():
    return page("空案半杯无名", "卷二 北军　第十二回　案　杯　名", B_HTML, height=600, tip="三格：空案与灯·半杯·无名的门籍")


FIGS = {"lu012-a-sanwu": a, "lu012-b-sanshi": b}
