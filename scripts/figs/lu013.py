# -*- coding: utf-8 -*-
"""LU013《第十三回 朱虚 军法行酒》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　亡杯</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M96 250 L150 250 L160 278 L86 278 Z" stroke-width="0.22"/>
      <path d="M96 250 L86 278" stroke-width="0.06"/>
      <path d="M88 254 L80 250 L80 262" stroke-width="0.1"/>
      <path d="M158 254 L166 250 L166 262" stroke-width="0.1"/>
      <path d="M92 268 L154 268" stroke-width="0.04"/>
      <ellipse cx="196" cy="272" rx="18" ry="5" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">杯倒扣在案邊　口朝下</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">滴下的一片　比杯口大</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只口朝下的耳杯</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">杯留著　人不在席上</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鋤</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M292 268 L420 206" stroke-width="0.2"/>
      <path d="M412 208 L436 208 L442 232 L414 234 Z" stroke-width="0.24"/>
      <path d="M416 214 L438 214" stroke-width="0.04"/>
      <path d="M292 268 L292 276" stroke-width="0.06"/>
    </g>
    <text x="360" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">柄長五尺　人站直了才使得上力</text>
    <text x="360" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鐵不寬　寬了推不動土</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄长木接铁的锄</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">用背不用刃　連根推出去</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　劍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M552 232 L646 232 L646 246 L552 246 Z" stroke-width="0.2"/>
      <path d="M552 232 L544 230 L544 248 L552 246" stroke-width="0.14"/>
      <path d="M646 234 L660 238 L650 258 L644 246" stroke-width="0.22"/>
      <path d="M646 240 L644 248" stroke-width="0.03"/>
      <path d="M600 238 L600 244" stroke-width="0.05"/>
      <path d="M686 252 L700 262" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">劍出了一半　收住</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">尖朝下　刃不向人</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄出了半截又收住的剑</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">銅箍撞在階石上　只響一下</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　名物三事：一只倒扣在案边、滴出一小片渍的耳杯、一柄长木接铁、用背不用刃的锄、一柄出了半截便收住、剑尖朝下的剑
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　空席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M56 234 L128 234 L128 278 L56 278 Z" stroke-width="0.2"/>
      <path d="M64 242 L120 242 M64 250 L120 250 M64 258 L120 258 M64 266 L120 266" stroke-width="0.05"/>
      <path d="M140 234 L212 234 L212 278 L140 278 Z" stroke-width="0.2"/>
      <path d="M150 250 Q176 240 198 250" stroke-width="0.08"/>
      <path d="M150 258 Q176 248 198 258" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">右邊一張空了　席上留一個圓痕</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">圓痕是坐出來的　不是疊出來的</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一处空了还热的席</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">餘溫一刻就散　散了下層還含著氣</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　可</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M318 216 L442 216 L442 272 L318 272 Z" stroke-width="0.05"/>
      <path d="M330 238 L420 238" stroke-width="0.16"/>
      <path d="M352 238 L352 264 L360 268" stroke-width="0.14"/>
      <path d="M372 246 L400 246 L400 262 L372 262 Z" stroke-width="0.12"/>
      <path d="M372 254 L400 254" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一個字　短　落地快</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">說的人不記得　聽的人記得</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一个“可”字</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">遞刀與按刀　是同一張嘴</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　轍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M524 250 L712 250 L712 266 L524 266 Z" stroke-width="0.06"/>
      <path d="M524 270 L712 270 L712 282 L524 282 Z" stroke-width="0.06"/>
      <path d="M534 256 L702 256" stroke-width="0.14"/>
      <path d="M534 276 L702 276" stroke-width="0.14"/>
      <path d="M600 266 L600 270" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩道轍　中間是輪距</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">車來得密　轍就深到壓不下去</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道压不下去的辙</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">來過的人　走過那一趟　就算站在這一邊了</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　義理三事：一张旁边空着、空处留着圆痕的席、一个字占一格、横竖口三笔的“可”、两道深到压不下去的车辙
</div>
</div>
"""


def a():
    return page("杯锄剑", "卷二 北军　第十三回　杯　鋤　劍", A_HTML, height=600, tip="三格：倒扣的耳杯·锄·出了半截的剑")


def b():
    return page("空席可辙", "卷二 北军　第十三回　席　可　轍", B_HTML, height=600, tip="三格：空席·可字·车辙")


FIGS = {"lu013-a-sanwu": a, "lu013-b-sanshi": b}
