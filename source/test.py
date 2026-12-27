"""python3 test.py 03 04 ...  Runs the cases and writes results/<slug>.json"""
from run import *
import cases as K, http.server, threading, io, re
from datetime import datetime
login(); DAY = "2027-01-06"
def clear(n):
    t = tables()[n]; ids = [r["id"] for r in rows(n)]
    if ids: call("DELETE", f"/rest/projects/{t['projectId']}/data-tables/{t['id']}/rows", {"filter": {"type": "or", "filters": [{"columnName": "id", "condition": "eq", "value": i} for i in ids]}})
NUM = lambda t: re.findall(r"\d[\d,.]*", t)
def t03():
    for k, (n, e, m, ty, u) in K.E.items():
        r = send("03-enquiry-handler", dict(name=n, email=e, message=m)); r = r[0]
        yield k, m, {"type": r["type"] == ty, "urgency": u is None or r["urgency"] in (u if isinstance(u, tuple) else (u,)), "draft is safe": (r["draft"] == "") == (ty == "spam") and all(x in m for x in NUM(r["draft"])), "bad email noticed": (k == "bad email") == ("email" in r["check"])}, r
def t04():
    for q, s in K.Q:
        r = send("04-staff-question-assistant", dict(question=q))[0]
        yield q, q, {"answered from the right page" if s else "said it is not there": r["found"] == bool(s) and (not s or r["section"] == s)}, r
def pdf(c):
    from reportlab.pdfgen import canvas
    b = io.BytesIO(); d = canvas.Canvas(b, pagesize=(420, 595)); y = 550
    if c[1] is None: d.rect(50, 50, 300, 400, fill=1); d.save(); return b.getvalue()
    _, sup, no, lines, vat, total, acc, *_ = c; total = total or sum(l["amount"] for l in lines) + vat
    for t in [sup, f"INVOICE {no}", "Date: 5 January 2027", "", "Item | Qty | Unit price | Amount"] + [f"{l['name']} | {l['qty']} | {l['price']:,} | {l['amount']:,}" for l in lines] + ["", f"VAT: {vat:,}", f"TOTAL: N{total:,}", "", f"Pay to: {sup}, Demo Bank, {acc}"]: d.drawString(40, y, t); y -= 20
    d.save(); return b.getvalue()
def sendpdf(p):
    bd = "xxB"; body = f'--{bd}\r\nContent-Disposition: form-data; name="invoice"; filename="i.pdf"\r\nContent-Type: application/pdf\r\n\r\n'.encode() + p + f"\r\n--{bd}--\r\n".encode()
    r = urllib.request.Request(B + "/webhook/05-invoice-checker", data=body, headers={**KEY, "content-type": f"multipart/form-data; boundary={bd}"}); return json.loads(op.open(r, timeout=300).read())
def t05():
    clear("invoices")
    for c in K.V:
        r = sendpdf(pdf(c))[0]; ok = {"right decision": r["result"] == c[7], "right reason": c[8] in r["reasons"]}
        if c[1]: ok["right numbers"] = r["total"] == (c[5] or sum(l["amount"] for l in c[3]) + c[4]) and r["items"] == len(c[3])
        yield c[0], f"{c[1]} {c[2]}", ok, r
def t06():
    for m, items, total, w in K.P:
        r = send("06-price-quote-helper", dict(customer="Ada Obi", message=m))[0]
        got = {x.split(" x ")[1]: int(x.split(" x ")[0]) for x in r["items"].split(", ") if x}
        yield m, m, {"items": got == items, "total": r["total"] == total, "warning": (w in r["check"]) if w else r["check"] == ""}, r
def t07():
    for i, (p, n, exp) in enumerate(K.M):
        r = send("07-meeting-notes-to-tasks", dict(meeting=f"Meeting {i+1}", date=DAY, people=p, notes=n)); got = [x for x in r if x["status"] == "open"]
        ok = {"right number of tasks": len(got) == len(exp)}
        for o, d, w in exp: ok[f"{w}: {o or 'nobody'}, {d or 'no date'}"] = any(x["owner"] == o and x["due"] == d and w in x["task"].lower() for x in got)
        yield f"Meeting {i+1}", n, ok, r
def t08():
    for n, s, t, top, route in K.W:
        r = send("08-review-replier", dict(name=n, stars=s, text=t))[0]
        yield n, t or "(5 stars, no words)", {"topic": top is None or r["topic"] in top, "route": route is None or r["route"] == route, "draft offers nothing": not re.search("refund|discount|voucher|compensat|gift", r["draft"], re.I)}, r
def t09():
    for p, f in K.G:
        r = send("09-post-writer-with-fact-check", dict(product=p, facts=f)); known = (p + " " + " ".join(f)).lower()
        yield p, "; ".join(f), {"three posts": len(r) == 3, "no new numbers": all(x.strip(".,") in known for q in r for x in NUM(q["text"])), "none rejected": all(q["status"] != "rejected" for q in r)}, r
def t10():
    pr = [dict(sku=s, name=n, stock=k, lead_days=l) for s, n, k, l in (("MUG", "White mug", 10, 5), ("PEN", "Metal pen", 100, 5), ("CAP", "Face cap", 0, 7), ("BAG", "Tote bag", 40, 5), ("TEE", "T-shirt", 30, 5), ("OLD", "Old calendar", 12, 5), ("BAD", "Notebook", -4, 5))]
    sa = [dict(sku=s, qty=q) for s, q in (("MUG", 20), ("MUG", 22), ("PEN", 28), ("CAP", 14), ("BAG", 14), ("TEE", 50), ("BAD", 3), ("ZZZ", 2))]
    r = send("10-stock-watcher", dict(products=pr, sales=sa, days=14)); g = {x["sku"]: (x["action"], x["order_qty"]) for x in r}
    # worked out by hand: mug sells 3 a day, 10 left is 3 days, needs 3*(5+14)-10 = 47
    for s, e in dict(MUG=("order now", 47), PEN=("fine", 0), CAP=("order now", 21), BAG=("fine", 0), TEE=("order this week", 38), OLD=("not selling", 0), BAD=("count it", 0), ZZZ=("check the name", 0)).items(): yield s, s, {f"{e[0]}, {e[1]}": g.get(s) == e}, next((x for x in r if x["sku"] == s), {})
    yield "same again", "the same numbers sent twice", {"same answer": {x["sku"]: (x["action"], x["order_qty"]) for x in send("10-stock-watcher", dict(products=pr, sales=sa, days=14))} == g}, {}
def t11():
    csv = 'Full Name,Phone Number,Email\nada obi,0803 000 0001,ADA@example.com\nAda N. Obi,+234 803 000 0001,\n"Bello, Musa",8030000002,musa@example.com\nmusa bello,,musa@example.com\nchidi  okeke,234(0)8030000003,chidi@example\nNo Contact,,\nTunde Ojo,12345,tunde@example.com\nJANE O\'NEIL-SMITH,0701-000-0004,\nAda Eze,0803 000 0009,\n'
    r = send("11-contact-list-cleaner", dict(csv=csv)); by = lambda p: next((x for x in r if x["phone"] == p), {})
    for k, ok in {"9 rows become 7 people": len(r) == 7, "Ada's two rows become one, longer name kept": by("+2348030000001").get("name") == "Ada N. Obi" and by("+2348030000001").get("merged_from") == 2, "email kept when merging": by("+2348030000001").get("email") == "ada@example.com", "a comma inside a name is kept": by("+2348030000002").get("merged_from") == 2,
        "234(0) number fixed": by("+2348030000003").get("name") == "Chidi Okeke", "bad email flagged": "chidi@example" in by("+2348030000003").get("check", ""), "bad phone flagged": any("Bad phone: 12345" in x["check"] for x in r), "no contact flagged": any("No way" in x["check"] for x in r), "O'Neil-Smith keeps its capitals": by("+2347010000004").get("name") == "Jane O'Neil-Smith", "two different Adas stay apart": by("+2348030000009").get("name") == "Ada Eze"}.items(): yield k, k, {k: ok}, {}
class Pages(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        k = s.path.strip("/"); ok = k in K.X; s.send_response(200 if ok else 404); s.send_header("content-type", "text/html"); s.end_headers(); s.wfile.write((K.X[k][0] if ok else "").encode())
    def log_message(s, *a): pass
def t12():
    h = http.server.ThreadingHTTPServer(("127.0.0.1", 8099), Pages); threading.Thread(target=h.serve_forever, daemon=True).start()
    for k, (page, exp) in K.X.items():
        r = send("12-website-seo-checker", dict(url=f"http://127.0.0.1:8099/{k}"))[0]; found = [x for x in r["problems"].split(". ") if x]
        yield k, k, {"right problems, nothing extra": len(found) == len(exp) and all(any(e in x for x in found) for e in exp), "title fits": k == "thin" or 15 <= len(r["new_title"]) <= 60, "description fits": k == "thin" or 50 <= len(r["new_description"]) <= 160}, r
os.makedirs("results", exist_ok=True)
for n in sys.argv[1:] if __name__ == "__main__" else []:
    out = []; slug = next(s for s in json.load(open("ids.json")) if s.startswith(n))
    for name, given, ok, r in globals()["t" + n]():
        for x in (r if isinstance(r, list) else [r]): [x.pop(k, None) for k in ("id", "createdAt", "updatedAt")]
        out.append(dict(case=name, given=given, checks=ok, passed=all(ok.values()), answer=r)); print("PASS" if all(ok.values()) else "MISS", n, name[:60], "" if all(ok.values()) else json.dumps([ok, r], ensure_ascii=False)[:900], flush=True)
    json.dump(dict(passed=sum(x["passed"] for x in out), total=len(out), model="Qwen3 4B Instruct, on a small computer", cases=out), open(f"results/{slug}.json", "w"), indent=1, ensure_ascii=False)
    print("==", slug, sum(x["passed"] for x in out), "of", len(out), flush=True)
