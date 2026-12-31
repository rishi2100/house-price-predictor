"""Adds registration, login and logout. Start the app with: python auth.py"""
import json
import os
import secrets
import sqlite3
import urllib.parse
import urllib.request
from contextlib import closing
from pathlib import Path

from flask import abort, redirect, render_template_string, request, session, url_for
from markupsafe import escape
from werkzeug.security import check_password_hash, generate_password_hash

from ai_chat import app  # your app plus the AI chat

BASE_DIR = Path(__file__).resolve().parent
DB = BASE_DIR / "users.db"
KEY_FILE = BASE_DIR / "secret.key"

if not KEY_FILE.exists():
    KEY_FILE.write_text(secrets.token_hex(32))
app.secret_key = KEY_FILE.read_text()
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

with closing(sqlite3.connect(DB)) as db, db:
    db.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT NOT NULL)")

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ title }}</title>
<style>
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;align-content:center;gap:24px;padding:20px;color:#0b3a75;
 font-family:"Avenir Next",Avenir,"Segoe UI",sans-serif;
 background:linear-gradient(#ffffff14 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,#ffffff14 1px,transparent 1px) 0 0/28px 28px,#0b3a75}
main{width:100%;max-width:380px;background:#fff;padding:32px;border-radius:14px;animation:in .5s}
@keyframes in{from{opacity:0;transform:translateY(16px)}}
h2{margin:0 0 20px}label{display:block;font-weight:600;margin:14px 0 6px}
input{width:100%;font:inherit;padding:11px;border:2px solid #bcd3ef;border-radius:8px}
button{width:100%;margin-top:22px;font:inherit;font-weight:700;padding:13px;border:0;border-radius:8px;background:#ffc53d;color:#0b3a75;cursor:pointer}
.sso{display:block;margin-top:12px;padding:12px;text-align:center;border:2px solid #bcd3ef;border-radius:8px;font-weight:700;color:#0b3a75;text-decoration:none}.sso:hover{background:#eaf2fb}
.error{background:#fdecec;color:#8e1b1b;padding:12px;border-radius:8px}
.brand{margin:0;text-align:center;font-size:clamp(28px,7vw,46px);color:transparent;
 background:linear-gradient(90deg,#fff 30%,#ffc53d 50%,#fff 70%) 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;
 animation:drop .8s cubic-bezier(.3,1.6,.5,1),shine 3.5s linear infinite}
@keyframes drop{from{opacity:0;transform:translateY(-30px)}}
@keyframes shine{from{background-position:100% 0}to{background-position:-67% 0}}
@media(prefers-reduced-motion:reduce){main,.brand{animation:none}}
.stars{position:fixed;inset:0;z-index:-2;background:radial-gradient(#fff 1px,transparent 1.6px) 0 0/90px 90px,radial-gradient(#fff 1px,transparent 1.6px) 40px 55px/130px 130px;animation:twinkle 3s ease-in-out infinite alternate}
.moon{position:fixed;z-index:-1;top:8vh;right:18vw;width:70px;height:70px;border-radius:50%;background:#ffe9a8;box-shadow:0 0 50px #ffe9a8;animation:float 6s ease-in-out infinite alternate}
@keyframes lamp{50%{opacity:.35}}
@keyframes twinkle{from{opacity:.15}to{opacity:.6}}
@keyframes float{to{transform:translateY(18px)}}
@media(max-width:700px){.moon{display:none}}
@media(prefers-reduced-motion:reduce){.stars,.moon{animation:none}}
.smoke{fill:#fff;opacity:0;animation:smoke 2.4s ease-out infinite}
.win{animation:lamp 2s ease-in-out infinite}
@keyframes smoke{0%{opacity:.8}100%{opacity:0;transform:translate(-30px,-45px)}}
.town{position:fixed;bottom:0;left:0;width:100%;height:32vh;z-index:-1;pointer-events:none;fill:#06183a;filter:drop-shadow(0 -6px 12px #00000080)}
.town .win{fill:#ffc53d;animation:lamp 2.5s ease-in-out infinite}
.town .smoke{fill:#fff}
.coin{position:fixed;z-index:-1;font:700 38px sans-serif;color:#ffc53d;opacity:.5;text-shadow:0 8px 12px #000a;animation:coin 4s ease-in-out infinite}
@keyframes coin{50%{transform:scale(1.25) rotateY(180deg);opacity:.9}}
@media(max-width:700px){.coin{display:none}}
@media(prefers-reduced-motion:reduce){.town .win,.town .smoke,.coin{animation:none}}
</style></head><body><div class="stars"></div><div class="moon"></div>
<svg class="town" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M118 90h14v40h-14zM10 200V110L85 65L160 110V200z"/><path class="win" d="M37 125h18v18h-18zM103 125h18v18h-18z"/><circle class="smoke" cx="125" cy="80" r="7" style="animation-delay:0.8s"/><path d="M254 120h14v40h-14zM175 200V140L230 95L285 140V200z"/><path class="win" d="M195 155h18v18h-18zM243 155h18v18h-18z"/><circle class="smoke" cx="261" cy="110" r="7" style="animation-delay:0.8s"/><path d="M394 105h14v40h-14zM300 200V125L365 80L430 125V200z"/><path class="win" d="M323 140h18v18h-18zM381 140h18v18h-18z"/><circle class="smoke" cx="401" cy="95" r="7" style="animation-delay:0.0s"/><path d="M522 125h14v40h-14zM450 200V145L500 100L550 145V200z"/><path class="win" d="M468 160h18v18h-18zM512 160h18v18h-18z"/><circle class="smoke" cx="529" cy="115" r="7" style="animation-delay:0.0s"/><path d="M722 125h14v40h-14zM650 200V145L700 100L750 145V200z"/><path class="win" d="M668 160h18v18h-18zM712 160h18v18h-18z"/><circle class="smoke" cx="729" cy="115" r="7" style="animation-delay:1.6s"/><path d="M866 95h14v40h-14zM765 200V115L835 70L905 115V200z"/><path class="win" d="M790 130h18v18h-18zM852 130h18v18h-18z"/><circle class="smoke" cx="873" cy="85" r="7" style="animation-delay:0.0s"/><path d="M999 120h14v40h-14zM920 200V140L975 95L1030 140V200z"/><path class="win" d="M940 155h18v18h-18zM988 155h18v18h-18z"/><circle class="smoke" cx="1006" cy="110" r="7" style="animation-delay:1.6s"/><path d="M1149 85h14v40h-14zM1045 200V105L1118 60L1190 105V200z"/><path class="win" d="M1071 120h18v18h-18zM1135 120h18v18h-18z"/><circle class="smoke" cx="1156" cy="75" r="7" style="animation-delay:0.8s"/></svg>
<span class="coin" aria-hidden="true" style="left:8%;top:18%;animation-delay:-0s">₹</span><span class="coin" aria-hidden="true" style="left:18%;top:52%;animation-delay:-1s">$</span><span class="coin" aria-hidden="true" style="left:12%;top:78%;animation-delay:-2s">€</span><span class="coin" aria-hidden="true" style="left:26%;top:12%;animation-delay:-3s">£</span><span class="coin" aria-hidden="true" style="left:74%;top:14%;animation-delay:-1.5s">¥</span><span class="coin" aria-hidden="true" style="left:86%;top:42%;animation-delay:-2.5s">₹</span><span class="coin" aria-hidden="true" style="left:78%;top:68%;animation-delay:-0.5s">$</span><span class="coin" aria-hidden="true" style="left:92%;top:22%;animation-delay:-3.5s">€</span>
<h1 class="brand">House Price Predictor</h1><main>
<h2>{{ title }}</h2>
{% if error %}<p class="error" role="alert">{{ error }}</p>{% endif %}
<form method="post">
<input type="hidden" name="csrf" value="{{ csrf }}">
<label for="u">Username</label><input id="u" name="username" minlength="3" maxlength="30" autocomplete="username" required>
<label for="p">Password</label><input id="p" name="password" type="password" minlength="8" autocomplete="{{ 'new-password' if register else 'current-password' }}" required>
{% if register %}<label for="c">Confirm password</label><input id="c" name="confirm" type="password" minlength="8" autocomplete="new-password" required>{% endif %}
<button>{{ 'Create account' if register else 'Log in' }}</button>
</form>
<a class="sso" href="{{ url_for('google_login') }}">Sign in with Google</a>
<p>{% if register %}Have an account? <a href="{{ url_for('login') }}">Log in</a>{% else %}New here? <a href="{{ url_for('register') }}">Create an account</a>{% endif %}</p>
</main></body></html>"""


def csrf_token():
    return session.setdefault("csrf", secrets.token_hex(16))


@app.before_request
def protect():
    if request.endpoint in ("login", "register", "static", "google_login", "google_callback"):
        pass
    elif "user" not in session:
        return ({"error": "Log in first"}, 401) if request.path == "/chat" else redirect(url_for("login"))
    # Forms must carry the token; /chat only accepts JSON
    if request.method == "POST" and request.path != "/chat":
        if request.endpoint != "home" and request.form.get("csrf") != session.get("csrf"):
            abort(400, "Form expired. Reload the page and try again.")


def auth_page(register, error=None):
    title = "Create your account" if register else "Log in"
    return render_template_string(PAGE, title=title, register=register, error=error, csrf=csrf_token())


def sign_in(username):
    session.clear()
    session["user"] = username
    return redirect(url_for("home"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return auth_page(True)
    username = request.form.get("username", "").strip().lower()
    password = request.form.get("password", "")
    if not (3 <= len(username) <= 30 and username.isalnum()):
        return auth_page(True, "Username must be 3 to 30 letters or numbers.")
    if len(password) < 8:
        return auth_page(True, "Password must be at least 8 characters.")
    if password != request.form.get("confirm"):
        return auth_page(True, "The passwords don't match.")
    try:
        with closing(sqlite3.connect(DB)) as db, db:
            db.execute("INSERT INTO users VALUES (?, ?)",
                       (username, generate_password_hash(password, method="pbkdf2:sha256")))
    except sqlite3.IntegrityError:
        return auth_page(True, "That username is taken. Choose another.")
    return sign_in(username)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return auth_page(False)
    username = request.form.get("username", "").strip().lower()
    with closing(sqlite3.connect(DB)) as db:
        row = db.execute("SELECT password FROM users WHERE username = ?", (username,)).fetchone()
    if row is None or not check_password_hash(row[0], request.form.get("password", "")):
        return auth_page(False, "Wrong username or password.")
    return sign_in(username)


# Google single sign-on. Use google_client.json or these two environment variables.
GOOGLE_ID = os.environ.get("GOOGLE_CLIENT_ID")
GOOGLE_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET")
GOOGLE_FILE = BASE_DIR / "google_client.json"
if not (GOOGLE_ID and GOOGLE_SECRET) and GOOGLE_FILE.exists():
    keys = json.loads(GOOGLE_FILE.read_text())["web"]
    GOOGLE_ID, GOOGLE_SECRET = keys["client_id"], keys["client_secret"]


@app.route("/google")
def google_login():
    if not (GOOGLE_ID and GOOGLE_SECRET):
        return auth_page(False, "Google sign-in isn't set up yet.")
    session["state"] = secrets.token_urlsafe(24)
    params = dict(client_id=GOOGLE_ID, redirect_uri=url_for("google_callback", _external=True),
                  response_type="code", scope="openid email", state=session["state"])
    return redirect("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(params))


@app.route("/google/callback")
def google_callback():
    state = session.pop("state", None)
    code = request.args.get("code")
    if not code or not state or request.args.get("state") != state:
        return auth_page(False, "Google sign-in was cancelled or expired. Try again.")
    try:
        body = urllib.parse.urlencode(dict(
            code=code, client_id=GOOGLE_ID, client_secret=GOOGLE_SECRET,
            redirect_uri=url_for("google_callback", _external=True), grant_type="authorization_code")).encode()
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=15) as r:
            token = json.load(r)["access_token"]
        req = urllib.request.Request("https://openidconnect.googleapis.com/v1/userinfo",
                                     headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=15) as r:
            user = json.load(r)
        if not user.get("email_verified"):
            raise ValueError("Email not verified")
    except Exception:
        app.logger.exception("Google sign-in failed")
        return auth_page(False, "Google sign-in failed. Try again.")
    return sign_in(user["email"].lower())


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.after_request
def add_logout_button(response):
    if request.endpoint == "home" and response.status_code == 200:
        bar = (f'<form method="post" action="/logout" style="position:fixed;top:12px;right:12px;padding:0;margin:0;width:auto;z-index:5">'
               f'<input type="hidden" name="csrf" value="{csrf_token()}">'
               f'<button style="width:auto;padding:8px 14px;font-size:14px">Log out {escape(session["user"])}</button></form></body>')
        response.set_data(response.get_data(as_text=True).replace("</body>", bar))
    return response


# Same footer as the Mumbai page
CREDIT = """<style>
.foot{width:100%;background:transparent;color:#0b3a75;text-align:center;padding:24px;
 font-family:"Avenir Next",Avenir,"Segoe UI",sans-serif}
.foot .heart{display:inline-block;color:#ff4d6d;animation:beat 1.3s infinite}
@keyframes beat{30%{transform:scale(1.35)}60%{transform:scale(1)}}
@media(prefers-reduced-motion:reduce){.foot .heart{animation:none}}
</style><footer class="foot"><strong>Made with <span class="heart">&#10084;</span> by Rishi</strong></footer>"""

# On the login and register pages the footer stays at the bottom of the window
PINNED = "<style>body{padding-bottom:140px}.foot{position:fixed;left:0;bottom:0;color:#fff;text-shadow:0 1px 6px #000}</style>"


@app.after_request
def add_credit(response):
    """Adds the footer to every HTML page that doesn't already have it."""
    if response.mimetype == "text/html" and response.status_code == 200 and not response.direct_passthrough:
        html = response.get_data(as_text=True)
        if "by Rishi" not in html:
            extra = CREDIT
            if request.endpoint in ("login", "register", "google_login", "google_callback"):
                extra, mark = CREDIT + PINNED, "</body>"
                html = html.replace(mark, extra + mark, 1)
            elif "</main>" in html:
                # after </main>, so the footer scrolls with the page content
                html = html.replace("</main>", "</main>" + extra, 1)
            else:
                html = html.replace("</body>", extra + "</body>", 1)
            response.set_data(html)
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)