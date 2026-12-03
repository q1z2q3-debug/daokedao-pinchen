# -*- coding: utf-8 -*-
"""LU011《第十一回 称制 元年》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　曆册</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M74 214 L182 214 L182 280 L74 280 Z" stroke-width="0.2"/>
      <path d="M74 214 Q68 214 68 220 Q68 226 74 226" stroke-width="0.1"/>
      <path d="M80 226 L176 226 M80 236 L176 236 M80 246 L176 246 M80 256 L176 256 M80 266 L176 266 M80 276 L176 276" stroke-width="0.08"/>
      <path d="M150 214 L150 226" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一册畫十二道線　一道是一月</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">格不寫日　日由朔定</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一册画了格的历</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">格畫好了　日子才有地方進去</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　六玺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M316 220 L452 220 L452 280 L316 280 Z" stroke-width="0.22"/>
      <path d="M316 232 L452 232" stroke-width="0.16"/>
      <path d="M370 220 L398 220 L398 232 L370 232 Z" stroke-width="0.12"/>
      <path d="M330 246 L362 246 L362 266 L330 266 Z" stroke-width="0.1"/>
      <path d="M376 246 L408 246 L408 266 L376 266 Z" stroke-width="0.1"/>
      <path d="M422 246 L442 246 L442 266 L422 266 Z" stroke-width="0.1"/>
      <path d="M330 256 L362 256" stroke-width="0.04"/>
      <path d="M376 256 L408 256" stroke-width="0.04"/>
      <path d="M422 256 L442 256" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六枚同匣　六枚背朝上</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六面印文　只差一個字</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">六枚印</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一個字管一路事　六路六個字</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　詔版</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M566 186 L566 200 M670 186 L670 200" stroke-width="0.12"/>
      <path d="M560 186 L676 186" stroke-width="0.16"/>
      <path d="M560 200 L676 200 L676 278 L560 278 Z" stroke-width="0.22"/>
      <path d="M570 210 L666 210 M570 224 L666 224 M570 238 L666 238 M570 252 L666 252 M570 266 L666 266" stroke-width="0.05"/>
      <path d="M580 214 L606 214 L606 220 L580 220 Z" stroke-width="0.06"/>
      <path d="M614 214 L640 214 L640 220 L614 220 Z" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">版長二尺　先漆一遍</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">朱在漆下　日子久了透出來</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块悬在门旁的诏版</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">高過人頭　走過的人抬頭才看得見</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　名物三事：一卷画满横格、格中不写日的历册、一只六窝同匣的印匣、一块用绳吊在门旁、朱字压在漆下的诏版
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　空格</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M66 226 L96 226 L96 252 L66 252 Z" stroke-width="0.05"/>
      <path d="M104 226 L136 226 L136 252 L104 252 Z" stroke-width="0.16"/>
      <path d="M112 238 L128 238" stroke-width="0.06"/>
      <path d="M144 226 L176 226 L176 252 L144 252 Z" stroke-width="0.16"/>
      <path d="M152 238 L168 238" stroke-width="0.06"/>
      <path d="M184 226 L216 226 L216 252 L184 252 Z" stroke-width="0.16"/>
      <path d="M192 238 L208 238" stroke-width="0.06"/>
      <path d="M66 262 L216 262" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第一行前空一格　留給上一個年號</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">上一個斷了　格還空著</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一格空着</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">空著的格　不是忘了填</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　格網</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 210 L462 210 L462 272 L310 272 Z" stroke-width="0.06"/>
      <path d="M348 210 L348 272 M386 210 L386 272 M424 210 L424 272" stroke-width="0.06"/>
      <path d="M310 226 L462 226 M310 241 L462 241 M310 256 L462 256" stroke-width="0.06"/>
      <ellipse cx="367" cy="241" rx="4" ry="4" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十二個格　日子一格一格往裡走</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">走到哪一格　哪一格才有人</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一张格网与一点</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">格是死的　點是活的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　一尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M534 222 L644 222 L644 274 L534 274 Z" stroke-width="0.2"/>
      <path d="M544 232 L634 232 M544 244 L634 244 M544 256 L634 256" stroke-width="0.05"/>
      <path d="M656 248 L714 248 L714 274 L656 274 Z" stroke-width="0.2"/>
      <path d="M666 258 L706 258" stroke-width="0.04"/>
      <path d="M644 262 L656 262" stroke-width="0.06"/>
      <path d="M650 240 L650 244 M650 258 L650 262" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席在前　案靠牆　中間隔一尺</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一尺不到一塊磚</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一席一案隔着一尺</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不到一塊磚的距離　換了兩件東西的位置</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十一回　義理三事：一行格子里第一个框空着、一张十二格的网里只有一点、一席与一案之间那不到一块砖的一尺
</div>
</div>
"""


def a():
    return page("历册六玺诏版", "卷二 北军　第十一回　曆　璽　詔", A_HTML, height=600, tip="三格：历册·六枚印·诏版")


def b():
    return page("空格格网一尺", "卷二 北军　第十一回　空　格　尺", B_HTML, height=600, tip="三格：一格空着·格网与一点·一席一案隔一尺")


FIGS = {"lu011-a-sanwu": a, "lu011-b-sanshi": b}
