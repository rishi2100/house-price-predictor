"""Adds the Mumbai page to your app. Start everything with: python mumbai.py"""
import json
from pathlib import Path

import joblib
import pandas as pd
from flask import render_template_string, request

import ai_chat
from auth import app, csrf_token
import mumbai_theme

BASE = Path(__file__).resolve().parent
info = joblib.load(BASE / "models" / "mumbai_model.pkl")

# Map position of each locality: the middle of its listings' coordinates
geo = pd.read_csv(BASE / "dataset" / "mumbai_train.csv", usecols=["locality", "latitude", "longitude"])
geo = geo[geo.latitude.between(18.8, 19.6) & geo.longitude.between(72.7, 73.3) & geo.locality.isin(info["localities"])]
POINTS = [[name, round(float(r.latitude), 5), round(float(r.longitude), 5), int(info["median_by_locality"][name])]
          for name, r in geo.groupby("locality")[["latitude", "longitude"]].median().iterrows()]

# One navigation bar, shared by every page
NAV_CSS = """<style>.top{position:sticky;top:0;z-index:1000;height:56px;display:flex;align-items:center;gap:6px;padding:0 14px;background:#fff;border-bottom:3px solid #ffc53d;overflow-x:auto}
.top a,.top button{width:auto;margin:0;padding:8px 14px;border:0;border-radius:8px;font:600 15px "Avenir Next","Segoe UI",sans-serif;color:#0b3a75;background:none;text-decoration:none;white-space:nowrap;cursor:pointer}
.top a.on{background:#0b3a75;color:#fff}.top form{margin:0 0 0 auto;padding:0;width:auto;max-width:none}</style>"""


def nav(active):
    links = "".join(f'<a href="{url}" class="{"on" if url == active else ""}">{text}</a>'
                    for url, text in (("/", "USA (Ames)"), ("/mumbai", "Mumbai"), ("/assistant", "AI assistant")))
    return (NAV_CSS + f'<nav class="top">{links}<form method="post" action="/logout">'
            f'<input type="hidden" name="csrf" value="{csrf_token()}"><button>Log out</button></form></nav>')

ai_chat.SYSTEM += (
    "\nThe app also has a separate Mumbai model (prices in INR, from 2024 listings). "
    "PAGE DATA with city Mumbai refers to it, not to the Ames model.\nMUMBAI: "
    + json.dumps({"test_metrics": info["metrics"], "median_price_inr_by_locality":
                  info["median_by_locality"]})
)


def rupees(value):
    return f"₹{value / 1e7:.2f} crore" if value >= 1e7 else f"₹{value / 1e5:.2f} lakh"


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mumbai House Price Predictor</title>
<style>
*{box-sizing:border-box}
body{margin:0;min-height:100vh;color:#0b3a75;font-family:"Avenir Next",Avenir,"Segoe UI",sans-serif;
 background:linear-gradient(#10265c,#5b4b8a 55%,#f08a5d)}
.sky{position:fixed;bottom:0;left:0;width:100%;height:42vh;z-index:-1;fill:#0a1433}
main{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:20px;max-width:1150px;margin:auto;padding:20px}
.card{background:#fff;padding:24px;border-radius:14px;animation:in .5s}
@media(max-width:800px){main{grid-template-columns:1fr}}
@keyframes in{from{opacity:0;transform:translateY(16px)}}
h1{margin:12px 0}label{display:block;font-weight:600;margin:14px 0 6px}
input,select,button{width:100%;font:inherit;padding:11px;border:2px solid #bcd3ef;border-radius:8px;color:#0b3a75;background:#fff}
button{margin-top:20px;border:0;background:#ffc53d;font-weight:700;cursor:pointer}
.box{margin-top:20px;padding:16px;background:#eaf2fb;border-radius:8px}.big{font-size:34px;font-weight:700}
@media(prefers-reduced-motion:reduce){main{animation:none}}
</style></head><body>
{{ nav|safe }}
<svg class="sky" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<path d="M0 300V210h60v-60h40v90h30V120h50v130h40v-70h60v60h30V90h34v160h50v-40h40v-30h18v-30h14v-22c6-22 34-22 40 0v22h14v30h18v-40h14v-22c6-22 34-22 40 0v22h14v70h20V70h26v180h40V130h60v100h30v-90h40v80h50V60h20v190h60v-90h50v60h60v90z"/></svg>
<main><section class="card">
<h1>Mumbai house price</h1>
<form method="post" id="house">
<input type="hidden" name="csrf" value="{{ csrf }}">
<label for="locality">Locality</label><select id="locality" name="locality">{% for x in info.localities %}<option {% if f.locality == x %}selected{% endif %}>{{ x }}</option>{% endfor %}</select>
<label for="property_type">Property type</label><select id="property_type" name="property_type">{% for x in info.types %}<option {% if f.property_type == x %}selected{% endif %}>{{ x }}</option>{% endfor %}</select>
<label for="area">Area (sq ft)</label><input id="area" name="area" type="number" min="150" max="10000" value="{{ f.area }}" required>
<label for="bed">Bedrooms</label><input id="bed" name="bedroom_num" type="number" min="1" max="6" value="{{ f.bedroom_num }}" required>
<label for="bath">Bathrooms</label><input id="bath" name="bathroom_num" type="number" min="1" max="7" value="{{ f.bathroom_num }}" required>
<label for="furnished">Furnishing</label><select id="furnished" name="furnished">{% for x in info.furnished %}<option {% if f.furnished == x %}selected{% endif %}>{{ x }}</option>{% endfor %}</select>
<button>Predict price</button>
</form>
{% if error %}<div class="box" role="alert">{{ error }}</div>{% endif %}
{% if price %}<div class="box">Estimated asking price (2024 listings)<div class="big">{{ price }}</div>
<small>In testing, half of predictions were within {{ info.metrics.median_error_percent }}% of the listed price. Not a valuation.</small></div>{% endif %}
<p><a href="/assistant">Ask the AI assistant about this home</a></p>
</section><!--explore--></main>
<script>
const form = document.getElementById("house");
const inputs = Object.fromEntries(new FormData(form)); delete inputs.csrf;
try { sessionStorage.setItem("mumbai", JSON.stringify({ city: "Mumbai", estimate: {{ price|tojson }}, inputs, locality_median_inr: {{ median|tojson }} })); } catch {}
</script></body></html>"""


@app.route("/mumbai", methods=["GET", "POST"])
def mumbai():
    price = error = None
    f = dict(locality="Thane", property_type="Apartment", area=750, bedroom_num=2,
             bathroom_num=2, furnished="Unfurnished")
    if request.method == "POST":
        f.update(request.form.to_dict())
        try:
            row = {k: int(f[k]) for k in ("area", "bedroom_num", "bathroom_num")}
            if not (150 <= row["area"] <= 10000 and 1 <= row["bedroom_num"] <= 6 and 1 <= row["bathroom_num"] <= 7):
                raise ValueError
            row.update({k: f[k] for k in ("locality", "property_type", "furnished")})
            price = rupees(float(info["model"].predict(pd.DataFrame([row]))[0]))
        except ValueError:
            error = "Check the area, bedrooms and bathrooms, then try again."
    return render_template_string(PAGE, nav=nav("/mumbai"), info=info, f=f, price=price, error=error, csrf=csrf_token(),
                                  median=info["median_by_locality"].get(f["locality"]))


@app.after_request
def refine_usa_page(response):
    if request.endpoint == "home" and response.status_code == 200:
        fix = ('<style>#chatBtn,#chat,body>form[action="/logout"]:not(nav form){display:none!important}'
               '.stage{top:56px;height:calc(100vh - 56px);overflow:auto}main{min-height:calc(100vh - 56px)}</style>'
               '<script>try{sessionStorage.setItem("usa",JSON.stringify({city:"Ames",estimate_usd:document.getElementById("price")?.dataset.value,'
               'inputs:Object.fromEntries(new FormData(document.querySelector("main form")))}))}catch{}</script></body>')
        html = response.get_data(as_text=True).replace("<body>", "<body>" + nav("/"), 1)
        response.set_data(html.replace("</body>", fix))
    return response


CHAT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI assistant</title><style>
*{box-sizing:border-box}body{margin:0;font-family:"Avenir Next",Avenir,"Segoe UI",sans-serif;color:#0b3a75;background:#eaf2fb}
main{max-width:760px;margin:auto;padding:16px;height:calc(100vh - 56px);display:flex;flex-direction:column;gap:10px}
#log{flex:1;overflow:auto;display:flex;flex-direction:column;gap:10px}
#log p{margin:0;padding:12px 16px;border-radius:14px;background:#fff;max-width:80%;white-space:pre-line;animation:in .3s}
#log p.me{align-self:flex-end;background:#0b3a75;color:#fff}@keyframes in{from{opacity:0;transform:translateY(10px)}}
.row{display:flex;gap:8px;flex-wrap:wrap}input,select,button{font:inherit;padding:11px;border:2px solid #bcd3ef;border-radius:10px;color:#0b3a75;background:#fff}
input{flex:1;min-width:0}button{cursor:pointer}.send{background:#ffc53d;border:0;font-weight:700}
@media(prefers-reduced-motion:reduce){ #log p{animation:none} }
</style></head><body>{{ nav|safe }}<main>
<div class="row"><label for="city">Ask about</label><select id="city"><option value="mumbai">Mumbai</option><option value="usa">USA (Ames)</option></select></div>
<div id="log" aria-live="polite"><p>Hi! Make a prediction first, then ask me about it.</p></div>
<div class="row" id="chips"><button>Explain my estimate</button><button>Is it high for this area?</button><button>What should I check before buying?</button></div>
<form class="row" id="ask"><input id="q" aria-label="Your question" placeholder="Type your question" autocomplete="off"><button class="send">Send</button></form>
</main><script>
const log = document.getElementById("log"), box = document.getElementById("q"), history = [];
const say = (text, who) => { const p = document.createElement("p"); p.textContent = text; p.className = who || ""; log.append(p); log.scrollTop = log.scrollHeight; return p; };
async function ask(question) {
  say(question, "me");
  const bubble = say("Thinking…"), city = document.getElementById("city").value;
  let page = null;
  try { page = JSON.parse(sessionStorage.getItem(city)); } catch {}
  const context = { city, page, earlier: history.slice(-2) };
  try {
    const r = await fetch("/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question, context }) });
    if (!r.ok) throw new Error();
    bubble.textContent = (await r.json()).reply;
    history.push({ q: question, a: bubble.textContent.slice(0, 300) });
  } catch { bubble.textContent = "AI is unavailable. Check that Ollama is open, then try again."; }
  log.scrollTop = log.scrollHeight;
}
document.getElementById("ask").onsubmit = e => { e.preventDefault(); const q = box.value.trim(); box.value = ""; if (q) ask(q); };
document.querySelectorAll("#chips button").forEach(b => b.onclick = () => ask(b.textContent));
</script></body></html>"""


@app.route("/assistant")
def assistant():
    return render_template_string(CHAT, nav=nav("/assistant"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)