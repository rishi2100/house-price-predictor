"""Model figures, Mumbai locality rates and saved history for index.html."""
import csv, io, sqlite3, uuid
from flask import Response, before_render_template, g, request
from sklearn.inspection import permutation_importance
from sklearn.metrics import mean_absolute_error, r2_score

DB = "history.db"
COLS = "created, living_area, overall_qual, neighborhood, price"

def query(sql, args=()):
    con = sqlite3.connect(DB)
    with con:
        rows = con.execute(sql, args).fetchall()
    con.close()
    return rows

def add_extras(app, model=None, X_test=None, y_test=None, mumbai=None):
    query(f"CREATE TABLE IF NOT EXISTS history (user, {COLS})")
    shared = {}

    if model is not None and X_test is not None:
        # y_test must be in dollars. If you trained on log(price), convert both first.
        pred = model.predict(X_test)
        imp = permutation_importance(model, X_test, y_test, n_repeats=5, random_state=0)
        vals = [max(v, 0) for v in imp.importances_mean]
        total = sum(vals) or 1
        shared["insights"] = {
            "mae": mean_absolute_error(y_test, pred),
            "r2": r2_score(y_test, pred),
            "importance": sorted(((c, round(100 * v / total)) for c, v in zip(X_test.columns, vals)),
                                 key=lambda x: -x[1]),
        }

    if mumbai is not None:  # DataFrame with columns: locality, price (rupees), area (sq ft)
        med = (mumbai.price / mumbai.area).groupby(mumbai.locality).median().nlargest(10)
        shared["mumbai_rates"] = [(n, v, 100 * v / med.max()) for n, v in med.items()]

    def user():
        return request.cookies.get("hid") or g.setdefault("hid", uuid.uuid4().hex)

    def mine():
        return query(f"SELECT {COLS} FROM history WHERE user=? ORDER BY rowid DESC LIMIT 20", (user(),))

    @app.context_processor
    def inject():
        return dict(shared, history=mine())

    def save(sender, template, context, **extra):
        price = context.get("prediction")
        if template.name == "index.html" and request.method == "POST" and price is not None:
            f = request.form
            query("INSERT INTO history VALUES (?, datetime('now','localtime'), ?, ?, ?, ?)",
                  (user(), f.get("living_area"), f.get("overall_qual"), f.get("neighborhood"), float(price)))
            context["history"] = mine()

    # runs just before the page renders, so the new row shows immediately
    before_render_template.connect(save, app, weak=False)

    @app.after_request
    def keep_id(resp):
        if "hid" in g:
            resp.set_cookie("hid", g.hid, max_age=31536000, httponly=True, samesite="Lax")
        return resp

    @app.route("/history.csv")
    def history_csv():
        out = io.StringIO()
        w = csv.writer(out)
        w.writerow(COLS.split(", "))
        w.writerows(mine())
        return Response(out.getvalue(), mimetype="text/csv",
                        headers={"Content-Disposition": "attachment; filename=history.csv"})
