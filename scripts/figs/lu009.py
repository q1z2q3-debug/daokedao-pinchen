# -*- coding: utf-8 -*-
"""LU009《第九回 诸吕 王吕》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M66 224 L190 224 L190 278 L66 278 Z" stroke-width="0.24"/>
      <path d="M66 236 L190 236" stroke-width="0.12"/>
      <path d="M120 224 L136 224 L136 236 L120 236 Z" stroke-width="0.14"/>
      <path d="M126 227 L130 227 M126 230 L130 230" stroke-width="0.03"/>
      <path d="M76 250 L180 250" stroke-width="0.04"/>
      <path d="M200 246 L232 246" stroke-width="0.16"/>
      <path d="M232 246 Q238 246 238 252 Q238 258 232 258 L200 258" stroke-width="0.16"/>
      <path d="M212 246 L212 258 M224 246 L224 258" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">漆匣長一尺二　封泥換新的</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帛卷好　從右往左卷</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一匣盟书</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">封泥在合縫上　舊泥收在匣底</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　血刀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M298 226 L346 226" stroke-width="0.22"/>
      <path d="M298 226 Q292 240 300 250" stroke-width="0.2"/>
      <path d="M346 226 Q352 240 344 250" stroke-width="0.2"/>
      <path d="M300 250 L344 250" stroke-width="0.18"/>
      <path d="M306 252 L338 252" stroke-width="0.1"/>
      <path d="M312 250 L312 262 M332 250 L332 262" stroke-width="0.1"/>
      <path d="M306 262 L338 262" stroke-width="0.14"/>
      <path d="M306 230 L338 230" stroke-width="0.05"/>
      <path d="M372 258 L456 258" stroke-width="0.2"/>
      <path d="M372 258 L444 246" stroke-width="0.14"/>
      <path d="M444 246 L456 258" stroke-width="0.14"/>
      <path d="M456 258 L470 264" stroke-width="0.16"/>
      <path d="M470 264 L480 268" stroke-width="0.12"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">盂口一道舊缺口　血從缺口滲一點</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">刀一尺三寸　刃平</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">半盂之血与一柄刀</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">取了血　馬就不上階了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M552 244 L680 244 L680 280 L552 280 Z" stroke-width="0.22"/>
      <path d="M556 248 L676 248 L676 276 L556 276 Z" stroke-width="0.08"/>
      <path d="M596 248 L636 248 L636 264 L596 264 Z" stroke-width="0.14"/>
      <path d="M606 248 L606 264 M616 248 L616 264 M626 248 L626 264" stroke-width="0.05"/>
      <path d="M604 240 L628 240" stroke-width="0.16"/>
      <path d="M604 240 Q604 234 616 234 Q628 234 628 240" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">印床一個窩　窩比印大一分</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四周留一線　印才取得出來</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一方新印</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">四字反刻　蓋出來才是正的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　名物三事：一只换了新封泥的漆匣与一卷帛、半盂血旁横着一柄一尺三寸的刀、一方压在印床浅窝里的新铜印
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　兩向</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M78 214 L186 214" stroke-width="0.22"/>
      <path d="M186 214 L176 209 M186 214 L176 219" stroke-width="0.12"/>
      <path d="M78 252 L186 252" stroke-width="0.22"/>
      <path d="M78 252 L88 247 M78 252 L88 257" stroke-width="0.12"/>
      <path d="M78 226 L186 226" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上條往下　是詔　有力氣</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">下條往上　是請　有名字</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两条反向的线</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">話一樣　路不一樣　擔的人就不一樣</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M290 230 L462 230 L462 274 L290 274 Z" stroke-width="0.2"/>
      <path d="M296 240 L356 240 M296 250 L356 250 M296 260 L356 260" stroke-width="0.08"/>
      <path d="M362 240 L376 240 M382 240 L388 240 M394 240 L398 240" stroke-width="0.05"/>
      <path d="M404 244 L404 262" stroke-width="0.04"/>
      <path d="M290 252 L462 252" stroke-width="0.03"/>
      <path d="M356 276 L368 282" stroke-width="0.1"/>
      <path d="M368 276 L372 282" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">左半濕　右半乾　中間沒有一道界</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">水從縫裡進去　看不見</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块半湿的布</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">王諸呂為漸　漸是水浸布</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　數</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M528 226 L528 276 M535 226 L535 276 M542 226 L542 276 M549 226 L549 276 M556 226 L556 276 M563 226 L563 276 M570 226 L570 276 M577 226 L577 276 M584 226 L584 276" stroke-width="0.12"/>
      <path d="M598 226 L598 276 M605 226 L605 276 M612 226 L612 276 M619 226 L619 276" stroke-width="0.12"/>
      <path d="M634 226 L634 276 M641 226 L641 276" stroke-width="0.12"/>
      <path d="M660 244 L700 244" stroke-width="0.02"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">九　四　二</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第三日　出去成五　回來四</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三个数</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">數不會說錯　話會</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　義理三事：一上一下两条反向的线、一块左边湿了右边还干的布、九与四与二的三组竖线
</div>
</div>
"""


def a():
    return page("匣血印", "卷一 长乐　第九回　匣　刀　印", A_HTML, height=600, tip="三格：一匣盟书·半盂之血与刀·一方新印")


def b():
    return page("两向渐数", "卷一 长乐　第九回　詔　漸　數", B_HTML, height=600, tip="三格：两条反向的线·半湿的布·三个数")


FIGS = {"lu009-a-sanwu": a, "lu009-b-sanshi": b}
