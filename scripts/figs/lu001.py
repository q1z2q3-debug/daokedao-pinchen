# -*- coding: utf-8 -*-
"""LU001《第一回 长乐 四日不发丧》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M92 278 L92 198 M186 278 L186 198" stroke-width="0.24"/>
      <path d="M82 198 L196 198 M82 190 L196 190" stroke-width="0.18"/>
      <path d="M96 206 L134 206 L134 270 L96 270 Z" stroke-width="0.16"/>
      <path d="M144 206 L182 206 L182 270 L144 270 Z" stroke-width="0.16"/>
      <path d="M96 216 L182 216" stroke-width="0.2"/>
      <path d="M92 212 L92 220 M186 212 L186 220" stroke-width="0.14"/>
      <circle cx="115" cy="236" r="5" stroke-width="0.1"/>
      <circle cx="163" cy="236" r="5" stroke-width="0.1"/>
      <path d="M134 206 L134 270 M144 206 L144 270" stroke-width="0.04"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四日　殿門不開</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門一動　樞就響一聲</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">兩扇與一闩</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一個人過　不必有人看見</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　漏</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M338 210 L352 226 L342 244 L346 258 L358 266 L380 270 L402 266 L414 258 L418 244 L408 226 L422 210" stroke-width="0.24"/>
      <path d="M334 208 L426 208 L426 214 L334 214 Z" stroke-width="0.1"/>
      <path d="M380 208 L380 176" stroke-width="0.14"/>
      <path d="M372 176 L388 176" stroke-width="0.1"/>
      <path d="M374 190 L386 190 M374 198 L386 198" stroke-width="0.05"/>
      <path d="M384 266 L384 278" stroke-width="0.06"/>
      <ellipse cx="384" cy="278" rx="3" ry="1.5" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">銅壺滴漏　在殿角</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一夜　箭上一格</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">壺與箭</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夜里黑　只有漏在動</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　衰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M600 200 L652 200 L656 222 L652 274 L600 274 L596 222 Z" stroke-width="0.24"/>
      <path d="M596 212 L548 212 L544 230 L596 230" stroke-width="0.16"/>
      <path d="M656 212 L704 212 L708 230 L656 230" stroke-width="0.16"/>
      <path d="M612 186 L626 212 L640 186" stroke-width="0.14"/>
      <path d="M600 222 L652 222" stroke-width="0.06"/>
      <path d="M600 274 L604 282 M610 274 L614 282 M620 274 L624 282 M630 274 L634 282 M640 274 L644 282 M650 274 L654 282" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">斬衰　不縫邊</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">邊散了　是給活人看的</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件麻衣</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">麻還沒有發下來</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　名物三事：一扇关着四日的殿门、一只铜壶与一支浮箭、一件剪了边不缝的麻衣
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　四刻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M120 262 L172 190" stroke-width="0.22"/>
      <path d="M120 262 L112 272 L180 186 L172 190" stroke-width="0.16"/>
      <path d="M132 246 L148 246 M140 234 L156 234 M148 222 L164 222 M156 210 L172 210" stroke-width="0.1"/>
      <ellipse cx="116" cy="268" rx="7" ry="4" stroke-width="0.08"/>
    </g>
    <text x="126" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四日是四個夜</text>
    <text x="126" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">夜裡黑　只有一件事在動</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">箭上四刻</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一格一刻　一刻一口氣一百步</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　兩軍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <path d="M296 200 L356 200 L356 232 L296 232 Z" stroke-width="0.16"/>
      <path d="M404 176 L464 176 L464 208 L404 208 Z" stroke-width="0.16"/>
      <path d="M320 208 L320 224 M332 208 L332 224 M344 208 L344 224" stroke-width="0.04"/>
      <path d="M416 184 L416 200 M428 184 L428 200 M440 184 L440 200" stroke-width="0.04"/>
      <path d="M356 216 L400 214" stroke-width="0.1"/>
      <path d="M336 234 L354 248 M420 210 L426 244" stroke-width="0.08"/>
      <path d="M354 244 L354 282 M426 244 L426 282" stroke-width="0.2"/>
      <path d="M344 236 L436 236 M348 244 L432 244" stroke-width="0.16"/>
      <path d="M354 274 L426 274" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十萬守滎陽　二十萬定燕代</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩處都不在關中</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">兩處與一關</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">連兵　是把號令變成一個人的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　一道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M580 196 L660 196 L660 272 L580 272 Z" stroke-width="0.2"/>
      <path d="M576 212 L664 212 M576 226 L664 226" stroke-width="0.12"/>
      <path d="M588 204 L652 204 M588 218 L646 218 M588 232 L650 232" stroke-width="0.05"/>
      <path d="M596 210 L608 210 M616 210 L628 210" stroke-width="0.03"/>
      <path d="M586 260 L654 200" stroke-width="0.14"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">名籍十戶　末尾畫一道</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一道斜線　這一片就算在這一年裡</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一斜線</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">畫在格上　不畫在人上</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　義理三事：一支刻着四夜的箭、两处远军与一道关、一片画了斜线的名籍
</div>
</div>
"""


def a():
    return page("门漏衰", "卷一 长乐　第一回　門　漏　衰", A_HTML, height=600, tip="三格：兩扇與一闩·壺與箭·一件麻衣")


def b():
    return page("四刻两军一道", "卷一 长乐　第一回　四刻　兩軍　一道", B_HTML, height=600, tip="三格：箭上四刻·兩處與一關·一斜線")


FIGS = {"lu001-a-sanwu": a, "lu001-b-sanshi": b}
