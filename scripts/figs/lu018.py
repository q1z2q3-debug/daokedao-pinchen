# -*- coding: utf-8 -*-
"""LU018《第十八回 郦寄 卖友》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M96 198 L186 198 L186 272 L96 272 Z" stroke-width="0.2"/>
      <path d="M104 210 L178 210 M104 222 L174 222 M104 234 L170 234" stroke-width="0.04"/>
      <path d="M96 246 L186 246 M96 252 L186 252" stroke-width="0.06"/>
      <path d="M124 240 L152 240 L152 262 L124 262 Z" stroke-width="0.1"/>
      <path d="M130 244 L146 244 M130 248 L142 248 M130 256 L138 256" stroke-width="0.02"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">書不厚　只一片簡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十幾個字　讀一遍就夠</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封只写十余字的书</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">上頭的字　不是商量的字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 240 L436 240 L436 272 L310 272 Z" stroke-width="0.18"/>
      <path d="M314 244 L432 244 L432 268 L314 268 Z" stroke-width="0.05"/>
      <path d="M310 240 L322 208 L470 202 L436 240 Z" stroke-width="0.14"/>
      <path d="M318 236 L460 208" stroke-width="0.03"/>
      <path d="M322 208 L470 202" stroke-width="0.1"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣開了蓋　蓋翻在一邊</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">翻著的蓋　比合著的蓋亮</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只开了盖的匣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亮　是因為裡頭空了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　弓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M586 206 Q578 230 580 256 Q582 270 596 272 Q610 270 612 256 Q614 230 606 206" stroke-width="0.16"/>
      <path d="M588 206 L604 206" stroke-width="0.1"/>
      <path d="M581 220 Q596 224 611 220" stroke-width="0.1"/>
      <path d="M580 224 Q596 228 611 224" stroke-width="0.18"/>
      <path d="M580 234 Q596 238 612 234" stroke-width="0.1"/>
      <path d="M580 238 Q596 242 612 238" stroke-width="0.18"/>
      <path d="M596 206 L596 190" stroke-width="0.1"/>
      <path d="M590 190 Q596 182 602 190" stroke-width="0.08"/>
      <path d="M584 248 L590 254 M608 248 L602 254" stroke-width="0.02"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弓在皮袋裡　袋不響</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">收著的弓　比張開的弓讓人放心</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只装在皮袋里的弓</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收著的　是還沒用過的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　名物三事：一封十余字的书、一只开盖的匣、一只装弓的皮袋
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M62 262 L62 214 L176 214 L176 262" stroke-width="0.3"/>
      <path d="M62 214 L176 214" stroke-width="0.36"/>
      <path d="M64 212 Q70 192 92 185 Q112 181 134 183 Q160 187 174 204" stroke-width="0.3"/>
      <path d="M70 210 Q92 196 134 194 Q158 196 170 206" stroke-width="0.03"/>
      <path d="M118 214 L118 196" stroke-width="0.08"/>
      <path d="M62 238 L176 238" stroke-width="0.05"/>
      <path d="M86 214 L86 262 M110 214 L110 262 M134 214 L134 262 M158 214 L158 262" stroke-width="0.04"/>
      <path d="M62 262 L176 262" stroke-width="0.3"/>
      <path d="M176 246 L192 241" stroke-width="0.1"/>
      <path d="M188 282 L188 262" stroke-width="0.1"/>
      <path d="M176 262 Q176 244 191 244 Q206 244 206 262 Q206 280 191 280 Q176 280 176 262" stroke-width="0.32"/>
      <path d="M180 262 Q180 250 191 250 Q202 250 202 262 Q202 274 191 274 Q180 274 180 262" stroke-width="0.03"/>
      <path d="M191 262 L191 249 M181 258 L201 258 M186 252 L196 266 M196 252 L186 266" stroke-width="0.03"/>
      <path d="M62 238 L44 234" stroke-width="0.1"/>
      <path d="M214 274 L216 278 M226 272 L228 276" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">書不厚　只一片簡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十幾個字　讀一遍就夠</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封只写十余字的书</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">上頭的字　不是商量的字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 240 L436 240 L436 272 L310 272 Z" stroke-width="0.18"/>
      <path d="M314 244 L432 244 L432 268 L314 268 Z" stroke-width="0.05"/>
      <path d="M310 240 L322 208 L470 202 L436 240 Z" stroke-width="0.14"/>
      <path d="M318 236 L460 208" stroke-width="0.03"/>
      <path d="M322 208 L470 202" stroke-width="0.1"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣開了蓋　蓋翻在一邊</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">翻著的蓋　比合著的蓋亮</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只开了盖的匣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亮　是因為裡頭空了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　弓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M586 206 Q578 230 580 256 Q582 270 596 272 Q610 270 612 256 Q614 230 606 206" stroke-width="0.16"/>
      <path d="M588 206 L604 206" stroke-width="0.1"/>
      <path d="M581 222 Q596 226 611 222" stroke-width="0.12"/>
      <path d="M580 236 Q596 240 612 236" stroke-width="0.12"/>
      <path d="M596 206 L596 190" stroke-width="0.1"/>
      <path d="M590 190 Q596 182 602 190" stroke-width="0.08"/>
      <path d="M584 248 L590 254 M608 248 L602 254" stroke-width="0.02"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弓在皮袋裡　袋不響</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">收著的弓　比張開的弓讓人放心</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只装在皮袋里的弓</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收著的　是還沒用過的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　名物三事：一封十余字的书、一只开盖的匣、一只装弓的皮袋
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M100 200 L176 200 L176 244 L100 244 Z" stroke-width="0.16"/>
      <path d="M100 208 L176 208 M100 236 L176 236" stroke-width="0.04"/>
      <path d="M108 200 L108 244 M120 200 L120 244 M132 200 L132 244 M144 200 L144 244 M156 200 L156 244 M168 200 L168 244" stroke-width="0.02"/>
      <path d="M118 262 Q118 242 138 242 Q158 242 158 262 Q158 282 138 282 Q118 282 118 262" stroke-width="0.1"/>
      <path d="M134 258 Q134 254 138 254 Q142 254 142 258 Q142 262 138 262 Q134 262 134 258" stroke-width="0.05"/>
      <path d="M138 244 L138 200" stroke-width="0.04"/>
      <path d="M100 234 L70 230" stroke-width="0.1"/>
      <path d="M176 234 L204 228" stroke-width="0.1"/>
      <path d="M204 228 L210 226" stroke-width="0.06"/>
      <path d="M196 274 L198 278 M214 274 L216 278 M230 272 L232 276" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">書不厚　只一片簡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十幾個字　讀一遍就夠</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封只写十余字的书</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">上頭的字　不是商量的字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 240 L436 240 L436 272 L310 272 Z" stroke-width="0.18"/>
      <path d="M314 244 L432 244 L432 268 L314 268 Z" stroke-width="0.05"/>
      <path d="M310 240 L322 208 L470 202 L436 240 Z" stroke-width="0.14"/>
      <path d="M318 236 L460 208" stroke-width="0.03"/>
      <path d="M322 208 L470 202" stroke-width="0.1"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣開了蓋　蓋翻在一邊</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">翻著的蓋　比合著的蓋亮</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只开了盖的匣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亮　是因為裡頭空了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　弓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M586 206 Q578 230 580 256 Q582 270 596 272 Q610 270 612 256 Q614 230 606 206" stroke-width="0.16"/>
      <path d="M588 206 L604 206" stroke-width="0.1"/>
      <path d="M581 222 Q596 226 611 222" stroke-width="0.12"/>
      <path d="M580 236 Q596 240 612 236" stroke-width="0.12"/>
      <path d="M596 206 L596 190" stroke-width="0.1"/>
      <path d="M590 190 Q596 182 602 190" stroke-width="0.08"/>
      <path d="M584 248 L590 254 M608 248 L602 254" stroke-width="0.02"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弓在皮袋裡　袋不響</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">收著的弓　比張開的弓讓人放心</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只装在皮袋里的弓</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收著的　是還沒用過的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　名物三事：一封十余字的书、一只开盖的匣、一只装弓的皮袋
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M98 206 L176 206 L176 252 L98 252 Z" stroke-width="0.16"/>
      <path d="M98 214 L176 214 M98 244 L176 244" stroke-width="0.04"/>
      <path d="M106 206 L106 252 M120 206 L120 252 M134 206 L134 252 M148 206 L148 252 M162 206 L162 252" stroke-width="0.02"/>
      <path d="M104 252 Q100 262 104 272 Q112 278 120 272 Q124 262 120 252 Q112 246 104 252" stroke-width="0.1"/>
      <path d="M154 252 Q150 262 154 272 Q162 278 170 272 Q174 262 170 252 Q162 246 154 252" stroke-width="0.1"/>
      <path d="M114 265 Q116 261 118 265 Q116 269 114 265" stroke-width="0.05"/>
      <path d="M164 265 Q166 261 168 265 Q166 269 164 265" stroke-width="0.05"/>
      <path d="M98 240 L70 236" stroke-width="0.1"/>
      <path d="M176 240 L204 234" stroke-width="0.1"/>
      <path d="M204 234 L210 232" stroke-width="0.06"/>
      <path d="M196 268 L198 272 M212 268 L214 272 M228 266 L230 270" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">書不厚　只一片簡</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十幾個字　讀一遍就夠</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一封只写十余字的书</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">上頭的字　不是商量的字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M310 240 L436 240 L436 272 L310 272 Z" stroke-width="0.18"/>
      <path d="M314 244 L432 244 L432 268 L314 268 Z" stroke-width="0.05"/>
      <path d="M310 240 L322 226 L448 226 L436 240" stroke-width="0.12"/>
      <path d="M322 226 L332 212 L458 212 L448 226" stroke-width="0.1"/>
      <path d="M332 212 L340 206 L466 206 L458 212" stroke-width="0.06"/>
      <path d="M322 226 L332 212 M310 240 L322 226" stroke-width="0.03"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">匣開了蓋　蓋翻在一邊</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">翻著的蓋　比合著的蓋亮</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只开了盖的匣</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">亮　是因為裡頭空了</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　弓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M586 206 Q578 230 580 256 Q582 270 596 272 Q610 270 612 256 Q614 230 606 206" stroke-width="0.16"/>
      <path d="M588 206 L604 206" stroke-width="0.1"/>
      <path d="M581 222 Q596 226 611 222" stroke-width="0.12"/>
      <path d="M580 236 Q596 240 612 236" stroke-width="0.12"/>
      <path d="M596 206 L596 190" stroke-width="0.1"/>
      <path d="M590 190 Q596 182 602 190" stroke-width="0.08"/>
      <path d="M584 248 L590 254 M608 248 L602 254" stroke-width="0.02"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">弓在皮袋裡　袋不響</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">收著的弓　比張開的弓讓人放心</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只装在皮袋里的弓</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收著的　是還沒用過的</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　名物三事：一封十余字的书、一只开盖的匣、一只装弓的皮袋
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M74 240 L170 240 L170 266 L74 266 Z" stroke-width="0.16"/>
      <path d="M78 244 L166 244 L166 262 L78 262 Z" stroke-width="0.05"/>
      <path d="M74 254 L60 254" stroke-width="0.1"/>
      <path d="M170 252 L206 246" stroke-width="0.1"/>
      <path d="M206 246 L212 240" stroke-width="0.06"/>
      <path d="M96 266 L96 250 M118 266 L118 250 M140 266 L140 250" stroke-width="0.03"/>
      <path d="M112 282 L112 272" stroke-width="0.06"/>
      <path d="M104 272 Q104 264 112 264 Q120 264 120 272 Q120 280 112 280 Q104 280 104 272" stroke-width="0.1"/>
      <path d="M150 276 L152 280 M170 276 L172 280 M190 276 L192 280 M210 274 L212 278" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">車不卸馬　隨時要走</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">卸了馬的車　是來過夜的</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一辆不卸马的车</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">轅前空著　蹄印卻在前面</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　珠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M298 258 L464 258 L464 276 L298 276 Z" stroke-width="0.16"/>
      <path d="M304 262 L458 262" stroke-width="0.04"/>
      <path d="M304 272 L458 272" stroke-width="0.05"/>
      <path d="M306 258 Q310 254 314 258 Q310 262 306 258" stroke-width="0.08"/>
      <path d="M336 256 Q340 252 344 256 Q340 260 336 256" stroke-width="0.08"/>
      <path d="M366 254 Q370 250 374 254 Q370 258 366 254" stroke-width="0.08"/>
      <path d="M396 256 Q400 252 404 256 Q400 260 396 256" stroke-width="0.08"/>
      <path d="M426 257 Q430 253 434 257 Q430 261 426 257" stroke-width="0.08"/>
      <path d="M316 244 L340 240 L364 238 L388 240 L412 244" stroke-width="0.04"/>
      <path d="M304 270 L458 270" stroke-width="0.02"/>
    </g>
    <text x="372" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">珠是圓的　落下去會滾</text>
    <text x="372" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">滾到門檻邊　被門檻擋住</text>
    <text x="380" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一线滚到门槛的珠</text>
    <text x="380" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">看著像數過　其實沒有人數</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M586 200 L640 200 L640 272 L586 272 Z" stroke-width="0.18"/>
      <path d="M592 208 L634 208" stroke-width="0.03"/>
      <path d="M604 236 L624 236 L624 260 L604 260 Z" stroke-width="0.04"/>
    </g>
    <text x="613" y="232" text-anchor="middle" font-size="15" fill="#1B1A17" stroke="none">賣</text>
    <text x="613" y="256" text-anchor="middle" font-size="15" fill="#1B1A17" stroke="none">交</text>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩字比一句話走得遠</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">走得遠　是因為它不必解釋</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片写着两个字的简</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">說人的那兩個字　會跟人一輩子</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十八回　義理三事：一辆不卸马的车、一线滚到门槛的珠、一片两个字的简
</div>
</div>
"""


def a():
    return page("书匣弓", "卷二 北军　第十八回　書　匣　弓", A_HTML, height=600, tip="三格：十余字的书·开盖的匣·装弓的皮袋")


def b():
    return page("车珠简", "卷二 北军　第十八回　車　珠　簡", B_HTML, height=600, tip="三格：不卸马的车·门槛前的珠·两个字的简")


FIGS = {"lu018-a-sanwu": a, "lu018-b-sanshi": b}
