# -*- coding: utf-8 -*-
"""LU008《第八回 七年秋 哭不哀》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　白布</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M64 240 L192 234 L192 276 L64 282 Z" stroke-width="0.22"/>
      <path d="M64 256 L192 250" stroke-width="0.06"/>
      <path d="M64 268 L192 262" stroke-width="0.06"/>
      <path d="M104 240 L140 282" stroke-width="0.14"/>
      <path d="M112 240 L148 282" stroke-width="0.1"/>
      <ellipse cx="130" cy="266" rx="7" ry="5" stroke-width="0.1"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">白布新帶一點黃　洗三水才白</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">麻帶一結　結打在後面</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一匹布一条带</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">結在後面　前面要看得見臉</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　幡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M330 282 L344 188" stroke-width="0.2"/>
      <path d="M344 196 L432 196 L432 262 L344 262" stroke-width="0.22"/>
      <path d="M352 208 L374 208 L374 226 L352 226 Z" stroke-width="0.06"/>
      <path d="M386 208 L416 208 L416 226 L386 226 Z" stroke-width="0.06"/>
      <path d="M344 196 L432 196" stroke-width="0.3"/>
      <path d="M432 200 L432 258" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">幡長一丈二　掛在高處</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寫的是名　不是字</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一支幡</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">巷口兩個角都看得見</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鼎豆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M556 232 L606 232" stroke-width="0.24"/>
      <path d="M556 232 Q548 258 566 262" stroke-width="0.24"/>
      <path d="M606 232 Q614 258 596 262" stroke-width="0.24"/>
      <path d="M566 262 L596 262" stroke-width="0.2"/>
      <path d="M566 262 L562 282 M596 262 L600 282 M581 262 L581 282" stroke-width="0.14"/>
      <path d="M558 226 Q556 218 566 218" stroke-width="0.1"/>
      <path d="M604 226 Q606 218 596 218" stroke-width="0.1"/>
      <path d="M566 236 L596 236" stroke-width="0.05"/>
      <path d="M632 244 L660 244 L654 256 L638 256 Z" stroke-width="0.14"/>
      <path d="M645 256 L645 274" stroke-width="0.1"/>
      <path d="M636 274 L654 274" stroke-width="0.12"/>
      <path d="M676 244 L704 244 L698 256 L682 256 Z" stroke-width="0.14"/>
      <path d="M689 256 L689 274" stroke-width="0.1"/>
      <path d="M680 274 L698 274" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼎三口　豆十二隻</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼎裡不煮東西　只是擺著</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">鼎与豆</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">數不能錯　錯了要重擺一遍</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　名物三事：一匹带黄的白布与一条打结的麻带、一支挂在高处的幡、一口三足鼎与两只细腰豆
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　聲淚</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M64 208 L80 196 L96 208 L112 196 L128 208 L144 196 L160 208 L176 196 L192 208" stroke-width="0.16"/>
      <path d="M128 244 L196 244" stroke-width="0.24"/>
      <ellipse cx="128" cy="228" rx="5" ry="7" stroke-width="0.14"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上面一道是聲　一聲一聲</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">下面一點是淚　停在半途</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">声与水</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">泣不下　是那一點沒有走到底</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兩半</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 226 L374 226 L374 268 L310 268 Z" stroke-width="0.2"/>
      <path d="M394 226 L458 226 L458 268 L394 268 Z" stroke-width="0.2"/>
      <path d="M374 226 L374 268" stroke-width="0.06"/>
      <path d="M394 226 L394 268" stroke-width="0.06"/>
      <path d="M364 226 L364 238 L374 244" stroke-width="0.1"/>
      <path d="M404 268 L404 256 L394 250" stroke-width="0.1"/>
      <path d="M322 234 L354 234 M322 244 L354 244" stroke-width="0.04"/>
      <path d="M414 250 L446 250 M414 260 L446 260" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">符是兩半　一半在君　一半在將</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">合在一處　兵才動</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两半之符</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">兩匣不能同時開</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　一刻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M600 186 L600 274" stroke-width="0.2"/>
      <path d="M624 190 L624 254" stroke-width="0.24"/>
      <path d="M588 226 L624 226 M588 238 L624 238 M588 250 L624 250 M588 262 L624 262" stroke-width="0.1"/>
      <path d="M580 282 Q580 266 600 262 L624 254" stroke-width="0.1"/>
      <ellipse cx="648" cy="252" rx="6" ry="8" stroke-width="0.16"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">漏裡有箭　箭上有刻</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">淚落的那一刻　箭正過一道刻</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一刻</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">那一刻不記　事後才有人補記</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第八回　義理三事：一道有声的折线下面一粒停在半途的泪、一片合不上也分不开的两半之符、一支箭与它正过的一道刻
</div>
</div>
"""


def a():
    return page("白布幡鼎", "卷一 长乐　第八回　布　幡　鼎", A_HTML, height=600, tip="三格：一匹布一条带·一支幡·鼎与豆")


def b():
    return page("声泪两半一刻", "卷一 长乐　第八回　聲　符　刻", B_HTML, height=600, tip="三格：声与水·两半之符·一刻")


FIGS = {"lu008-a-sanwu": a, "lu008-b-sanshi": b}
