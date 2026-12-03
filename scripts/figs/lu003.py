# -*- coding: utf-8 -*-
"""LU003《第三回 厕 一个字》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　欄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M84 262 L84 190 M104 262 L104 190 M124 262 L124 190" stroke-width="0.22"/>
      <path d="M80 196 L128 196 M80 224 L128 224" stroke-width="0.18"/>
      <path d="M84 262 L84 282 M104 262 L104 282 M124 262 L124 282" stroke-width="0.1"/>
      <path d="M148 228 L208 228 L208 250 L148 250 Z" stroke-width="0.2"/>
      <path d="M152 234 L204 234 M152 242 L198 242" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">欄六根　兩根埋在土裡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">槽底有一層糠　糠裡混著碎米</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">欄與槽</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">低兩尺的地方　水留得住</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　牌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M352 206 L408 206 L408 268 L352 268 Z" stroke-width="0.24"/>
      <path d="M362 206 Q362 186 380 184 Q398 186 398 206" stroke-width="0.12"/>
      <path d="M380 184 L380 176" stroke-width="0.06"/>
      <rect x="364" y="216" width="12" height="12" stroke-width="0.06"/>
      <rect x="384" y="216" width="12" height="12" stroke-width="0.06"/>
      <rect x="364" y="238" width="12" height="12" stroke-width="0.06"/>
      <rect x="384" y="238" width="12" height="12" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">牌長一尺　寬四寸</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩行　中間留一指寬</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一塊牌</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">掛的高度　是眼睛平著看的高度</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　藥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M576 220 L660 220 L652 250 L584 250 Z" stroke-width="0.24"/>
      <path d="M584 250 L584 258 L652 258 L652 250" stroke-width="0.14"/>
      <path d="M590 230 L646 230" stroke-width="0.05"/>
      <path d="M602 190 L640 204" stroke-width="0.14"/>
      <ellipse cx="600" cy="188" rx="9" ry="6" stroke-width="0.12"/>
      <ellipse cx="600" cy="188" rx="5" ry="3" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">飲喑藥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">碗是漆的　勺是銅的　柄短</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一碗一勺</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">短柄的勺　倒的時候手腕要壓下去</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　名物三事：一道六根木的栏与一只石槽、一块挂着的木牌、一碗漆碗一支铜勺
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　案</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M74 226 L208 226 L216 234 L82 234 Z" stroke-width="0.24"/>
      <path d="M82 234 L82 272 M208 234 L208 272" stroke-width="0.14"/>
      <path d="M100 214 L152 214 L152 226 L100 226 Z" stroke-width="0.14"/>
      <path d="M104 218 L148 218" stroke-width="0.04"/>
      <path d="M172 210 L186 210 L186 224 L172 224 Z" stroke-width="0.14"/>
      <path d="M172 210 L174 206 L188 206 L186 210" stroke-width="0.08"/>
      <path d="M196 194 L200 224" stroke-width="0.1"/>
      <path d="M192 194 L204 194" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">政是案上的四樣：冊　筆　印　詔</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">四樣都在　就是都不動</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一張空案</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">薄灰上有一道痕　是袖子掃出來的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鐘鼓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M276 282 L486 282" stroke-width="0.14"/>
      <path d="M296 258 L296 168 M446 258 L446 168" stroke-width="0.16"/>
      <path d="M288 168 L454 168" stroke-width="0.16"/>
      <path d="M312 168 L318 200 M424 168 L418 200" stroke-width="0.1"/>
      <path d="M318 200 L318 190 L422 190 L422 200" stroke-width="0.1"/>
      <path d="M340 200 L322 246 L418 246 L400 200" stroke-width="0.24"/>
      <path d="M322 246 L418 246" stroke-width="0.1"/>
      <path d="M334 218 L406 218 M330 234 L412 234" stroke-width="0.05"/>
      <path d="M368 200 L368 190 M364 190 L382 190 L378 200" stroke-width="0.1"/>
      <circle cx="436" cy="238" r="22" stroke-width="0.18"/>
      <circle cx="436" cy="238" r="14" stroke-width="0.06"/>
      <circle cx="436" cy="238" r="3" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鐘一枚　鼓一面</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鐘鼓一響　人就跟著響</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">鐘與鼓</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">跟著響的人　不必想</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　歲餘</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M538 240 L706 240" stroke-width="0.24"/>
      <path d="M548 240 L548 228 M562 240 L562 234 M576 240 L576 228 M590 240 L590 234 M604 240 L604 228 M618 240 L618 234 M632 240 L632 228 M646 240 L646 234 M660 240 L660 228 M674 240 L674 234 M688 240 L688 228 M700 240 L700 234" stroke-width="0.1"/>
      <path d="M538 240 L538 246 M706 240 L706 246" stroke-width="0.06"/>
      <path d="M552 256 L692 256" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">歲餘　是麥收一回過　又種一回</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩回的麥　兩種顏色</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">十二刻</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">第一回黃得亮　第二回黃得暗</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　義理三事：一张摆着四样却什么都不动的案、一架钟一面鼓、一条十二刻的年度线
</div>
</div>
"""


def a():
    return page("栏牌药", "卷一 长乐　第三回　欄　牌　藥", A_HTML, height=600, tip="三格：欄與槽·一塊牌·一碗一勺")


def b():
    return page("案钟鼓岁余", "卷一 长乐　第三回　案　鐘鼓　歲餘", B_HTML, height=600, tip="三格：一張空案·鐘與鼓·十二刻")


FIGS = {"lu003-a-sanwu": a, "lu003-b-sanshi": b}
