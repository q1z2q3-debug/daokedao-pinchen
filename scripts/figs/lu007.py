# -*- coding: utf-8 -*-
"""LU007《第七回 张后 他人子》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　名籍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M62 216 L96 216 L96 282 L62 282" stroke-width="0.2"/>
      <ellipse cx="96" cy="249" rx="8" ry="33" stroke-width="0.14"/>
      <path d="M64 228 Q80 224 94 228" stroke-width="0.08"/>
      <path d="M64 270 Q80 266 94 270" stroke-width="0.08"/>
      <path d="M116 246 L204 246 L204 264 L116 264 Z" stroke-width="0.2"/>
      <path d="M122 250 L132 250 M138 250 L148 250 M154 250 L164 250" stroke-width="0.06"/>
      <path d="M122 258 L132 258 M138 258 L148 258" stroke-width="0.06"/>
      <path d="M196 214 L208 240" stroke-width="0.12"/>
      <path d="M196 214 L198 208 L200 214" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一簡一行　先父　次母　後名</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">行不能亂　亂了來處就說不清</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一册一笔</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">新筆先泡水　泡到筆頭散開</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　襁褓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M344 236 L330 282 L436 282 L428 236 Z" stroke-width="0.24"/>
      <path d="M344 236 Q380 226 428 236" stroke-width="0.16"/>
      <path d="M338 250 Q360 256 376 250" stroke-width="0.06"/>
      <path d="M398 252 Q416 258 432 252" stroke-width="0.06"/>
      <path d="M336 246 L432 262" stroke-width="0.1"/>
      <path d="M430 246 L340 262" stroke-width="0.1"/>
      <ellipse cx="383" cy="254" rx="5" ry="4" stroke-width="0.08"/>
      <path d="M344 276 L348 280" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">布是舊布　洗過三水　貼臉不硌</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">帶打一個結　結在正中</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块襁褓</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">抱的人一手托後頸　頸還軟</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　門檻</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M552 262 L700 262 L700 282 L552 282 Z" stroke-width="0.24"/>
      <path d="M552 262 L566 250 L712 250 L700 262" stroke-width="0.18"/>
      <path d="M600 252 Q624 258 648 252" stroke-width="0.12"/>
      <path d="M556 268 L696 268" stroke-width="0.04"/>
      <path d="M548 258 L548 282 M704 258 L704 282" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">檻高六寸　棗木　踩十年才磨一點</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">磨的凹　正在人跺腳的地方</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道门槛</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">掃地的人不抬腳　腳橫過來滑過去</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　名物三事：一册摊开的竹简与一支新笔、一块洗过三水的旧布与一道打在正中的带、一道枣木门槛与其中磨出的一处凹
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　三名</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M60 236 L222 236 L222 266 L60 266 Z" stroke-width="0.2"/>
      <path d="M86 236 L86 266 M146 236 L146 266 M190 236 L190 266" stroke-width="0.08"/>
      <path d="M72 246 L78 246 M96 246 L102 246 M110 246 L116 246" stroke-width="0.06"/>
      <path d="M72 256 L78 256 M96 256 L102 256" stroke-width="0.06"/>
      <path d="M132 246 L140 246 M132 256 L140 256" stroke-width="0.04"/>
      <path d="M156 246 L182 246" stroke-width="0.06"/>
      <path d="M156 256 L176 256" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">父　母　名　三格一行</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">母那一格　只寫一個姓</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一行三名</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">姓寫上　名沒有寫</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　內外</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M356 218 L356 282" stroke-width="0.22"/>
      <path d="M408 218 L408 282" stroke-width="0.22"/>
      <path d="M348 218 L416 218" stroke-width="0.22"/>
      <path d="M348 210 L416 210" stroke-width="0.06"/>
      <path d="M308 228 L346 228 M308 238 L346 238 M308 248 L346 248 M308 258 L346 258 M308 268 L346 268" stroke-width="0.05"/>
      <path d="M418 238 L456 238 M418 258 L456 258" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">左邊線密　右邊線疏</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一道門　把人分成兩邊</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">门里门外</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">進來抬腳　出去低頭</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　空欄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M556 224 L708 224 L708 272 L556 272 Z" stroke-width="0.16"/>
      <path d="M594 224 L594 272 M632 224 L632 272 M670 224 L670 272" stroke-width="0.06"/>
      <path d="M566 236 L584 236 M566 248 L584 248 M566 260 L578 260" stroke-width="0.06"/>
      <path d="M604 236 L622 236 M604 248 L622 248" stroke-width="0.06"/>
      <path d="M680 236 L700 236 M680 248 L700 248 M680 260 L692 260" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四格一行　第三格空著</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">空不是漏　是寫的時候留的</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一栏空着</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">留一欄空　是讓人知道這裡原有字</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　義理三事：一行三格而母格只写一个姓、一道门把人分成线密线疏的两边、一行四格而第三格空着
</div>
</div>
"""


def a():
    return page("籍褓槛", "卷一 长乐　第七回　籍　褓　檻", A_HTML, height=600, tip="三格：一册一笔·一块襁褓·一道门槛")


def b():
    return page("三名内外空栏", "卷一 长乐　第七回　名　內外　空欄", B_HTML, height=600, tip="三格：一行三名·门里门外·一栏空着")


FIGS = {"lu007-a-sanwu": a, "lu007-b-sanshi": b}
