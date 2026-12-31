"""New look for the Mumbai and assistant pages. In mumbai.py add: import mumbai_theme"""
from flask import request

from auth import app

PHOTO = ("https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/"
         "Mumbai_Skyline_at_Night.jpg/1280px-Mumbai_Skyline_at_Night.jpg")

CSS = """<style>
@view-transition{navigation:auto}
.top{box-shadow:0 4px 18px #0b3a751f}
.top a{font-weight:700;transition:transform .25s,background .25s,color .25s}
.top a:visited{color:#0b3a75}.top a.on{color:#fff}
.top a:hover{transform:translateY(-2px);background:#0b3a75;color:#fff}
main{animation:rise .6s ease both}
@keyframes rise{from{opacity:0;transform:translateY(18px)}}
.card{box-shadow:0 18px 50px #0004}
input:hover,select:hover{border-color:#0b3a75}
.soon{max-width:1110px;margin:0 auto 20px;padding:28px;text-align:center;background:#fff;border-radius:14px;color:#0b3a75}
.about{max-width:1110px;margin:0 auto 20px;padding:28px;background:#fff;border-radius:14px;color:#0b3a75}
.soon b{display:inline-block;padding:8px 18px;border-radius:40px;background:#ffc53d}
.foot{background:#0b3a75;color:#fff;text-align:center;padding:24px;border-top:4px solid #ffc53d}
.foot a{color:#ffc53d}
.heart{display:inline-block;color:#ff4d6d;animation:beat 1.3s infinite}
@keyframes beat{30%{transform:scale(1.35)}60%{transform:scale(1)}}
@media(prefers-reduced-motion:reduce){main,.heart{animation:none}}
</style>"""

PHOTO_CSS = ("<style>body{background:linear-gradient(#0a1433b3,#0a143380),url('" + PHOTO
             + "') center/cover fixed,#10265c}.sky{display:none}</style>")

SOON = """<section class="soon" id="bengaluru"><h2>Bengaluru house prices</h2>
<b>Coming soon</b></section>"""

# Same moving background as the USA page: drifting glow and scrolling skyline
MOTION_CSS = '''<style>
body::before{content:"";position:fixed;inset:-20%;z-index:-1;pointer-events:none;
 background:radial-gradient(circle at 25% 30%,#7fb0ff55,transparent 35%),radial-gradient(circle at 75% 65%,#ffc53d40,transparent 32%);
 animation:drift 18s ease-in-out infinite alternate}
body::after{content:"";position:fixed;left:0;right:0;bottom:0;height:160px;z-index:-1;pointer-events:none;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 160'%3E%3Cpath fill='%23ffffff' fill-opacity='.09' d='M0 160V100L40 70l40 30v20h20V50h45v70h20V90l35-30 35 30v30h20V20h35v100h30V80h50v40h20V95l40-30 40 30v25h20V40h40v80h30v-20l35-25 35 25v60z'/%3E%3C/svg%3E") left bottom/600px 160px repeat-x;animation:city 40s linear infinite}
@keyframes drift{to{transform:translate(8%,-6%) scale(1.1)}}
@keyframes city{to{background-position:-600px bottom}}
@media(prefers-reduced-motion:reduce){body::before,body::after{animation:none}}
</style>'''

ABOUT = """<section class="about" id="about"><h2>About the data</h2>
<p>The Mumbai model is based on property listings from 2024. Estimates are asking prices, not final sale prices, and may not reflect today's market.</p>
<p>Inputs used: locality, property type, area, bedrooms, bathrooms and furnishing.</p></section>"""

FOOT = """<footer class="foot"><strong>Made with <span class="heart">&#10084;</span> by Rishi</strong>
<p><small>Estimates only, not a property valuation.</small></p></footer>"""

CREDIT = """<p style="text-align:center;margin:0;padding:8px;background:#0b3a75">
<small><a style="color:#fff" href="https://commons.wikimedia.org/wiki/File:Mumbai_Skyline_at_Night.jpg">
Photo: Cididity Hat, Wikimedia Commons, CC BY-SA</a></small></p>"""


@app.after_request
def theme(response):
    if request.endpoint not in ("mumbai", "assistant") or response.status_code != 200:
        return response
    html = response.get_data(as_text=True).replace(">USA (Ames)</a>", ">USA house prices</a>")
    css, end = CSS, ""
    if request.endpoint == "mumbai":
        css += PHOTO_CSS + MOTION_CSS
        end = ABOUT + SOON + FOOT + CREDIT
    html = html.replace("</head>", css + "</head>", 1).replace("</body>", end + "</body>", 1)
    response.set_data(html)
    return response