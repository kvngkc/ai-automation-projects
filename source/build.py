"""Builds the n8n workflow files from the pieces in code/.
python3 build.py <folder> <ai address> <ai model>"""
import json, sys, uuid, os
HERE = os.path.dirname(os.path.abspath(__file__))
PARSE = open(f"{HERE}/code/_parse.js").read()
R = lambda f: open(f"{HERE}/code/{f}").read().replace("//PARSE\n", PARSE)
J = lambda k: "={{ $json.%s }}" % k
S = lambda *enum: {"type": "string", **({"enum": list(enum)} if enum else {})}
N, I, B = {"type": "number"}, {"type": "integer"}, {"type": "boolean"}
A = lambda x: {"type": "array", "items": x}
def O(**p): return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}

class Flow:
    def __init__(s, slug, name, table, cols, url, model):
        s.slug, s.name, s.table, s.cols, s.url, s.model = slug, name, table, cols, url, model
        s.nodes, s.con, s.x, s.y, s.prev = [], {}, 0, 0, None
        s.start("Press this once", "manualTrigger", 1, {}, y=260)
        s.add("Make the table", "dataTable", 1.1, {"resource": "table", "operation": "create", "tableName": table, "columns": {"column": [{"name": k, "type": t} for k, t in cols.items()]}, "options": {"createIfNotExists": True}})
    def start(s, name, t, v, p, y=0, **k): s.x, s.y, s.prev = -220, y, None; return s.add(name, t, v, p, **k)
    def add(s, name, t, v, p, out=0, **k):
        s.x += 220
        s.nodes.append(dict(id=str(uuid.uuid5(uuid.NAMESPACE_DNS, s.slug + name)), name=name, type="n8n-nodes-base." + t, typeVersion=v, position=[s.x, s.y], parameters=p, **k))
        if s.prev: s.link(s.prev, name, out)
        s.prev = name; return s
    def link(s, a, b, out=0):
        m = s.con.setdefault(a, {"main": []})["main"]
        while len(m) <= out: m.append([])
        m[out].append({"node": b, "type": "main", "index": 0})
    def hook(s, name): return s.start(name, "webhook", 2, {"httpMethod": "POST", "path": s.slug, "authentication": "headerAuth", "responseMode": "lastNode", "responseData": "allEntries", "options": {}}, webhookId=s.slug)
    def settings(s, prompt, schema, *more): return s.add("Settings", "set", 3.4, {"assignments": {"assignments": [{"id": k, "name": k, "type": "string", "value": v} for k, v in (("ai_url", s.url), ("ai_model", s.model), ("instructions", R(prompt).strip()), ("answer_shape", json.dumps(schema)), *more)]}, "options": {}})
    def code(s, name, f): return s.add(name, "code", 2, {"jsCode": R(f)})
    def ai(s, name, inst="$('Settings').first().json.instructions", shape="$('Settings').first().json.answer_shape", out=0): return s.add(name, "httpRequest", 4.2, {"method": "POST", "url": "={{ $('Settings').first().json.ai_url }}", "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth", "sendBody": True, "specifyBody": "json",
        "jsonBody": ("={{ JSON.stringify({ model: $('Settings').first().json.ai_model, temperature: 0, messages: [{ role: 'system', content: $('Settings').first().json.instructions }, { role: 'user', content: $json.ask }], response_format: { type: 'json_schema', json_schema: { name: 'answer', strict: true, schema: JSON.parse($('Settings').first().json.answer_shape) } } }) }}").replace("$('Settings').first().json.instructions", inst).replace("$('Settings').first().json.answer_shape", shape),
        "options": {"timeout": 90000}}, retryOnFail=True, maxTries=3, waitBetweenTries=5000, onError="continueRegularOutput")
    def tbl(s): return {"__rl": True, "mode": "name", "value": s.table}
    def fields(s, c): return {"mappingMode": "defineBelow", "value": c, "matchingColumns": [], "schema": [{"id": k, "displayName": k, "required": False, "defaultMatch": False, "display": True, "type": s.cols[k], "canBeUsedToMatch": True} for k in c]}
    def save(s, name): return s.add(name, "dataTable", 1.1, {"resource": "row", "operation": "insert", "dataTableId": s.tbl(), "columns": s.fields({k: J(k) for k in s.cols}), "options": {}})
    def json(s): return dict(name=s.name, nodes=s.nodes, connections=s.con, settings={"executionOrder": "v1", "timezone": "Africa/Lagos"}, active=False)

def c(text, num="", yes=""): return {**{k: "string" for k in text.split()}, **{k: "number" for k in num.split()}, **{k: "boolean" for k in yes.split()}}

def flows(url, model):
    F = lambda *a: Flow(*a, url, model)
    f = F("03-enquiry-handler", "03. Enquiry handler", "enquiries", c("ref name email message type urgency summary draft check status"))
    f.hook("Someone fills in the form").settings("03p.txt", O(type=S("sales", "support", "job", "spam"), urgency=S("today", "this_week", "later"), summary=S(), reply=S())).code("Tidy the form", "03a.js").ai("Ask the AI to sort it and draft a reply").code("Check the draft", "03c.js").save("Save it for approval")
    f.start("Approve a reply", "formTrigger", 2.2, {"formTitle": "Approve a reply", "formDescription": "Read the draft, change it if you like, then decide.", "formFields": {"values": [{"fieldLabel": "Reference", "requiredField": True}, {"fieldLabel": "Final reply", "fieldType": "textarea", "requiredField": True}, {"fieldLabel": "Decision", "fieldType": "dropdown", "fieldOptions": {"values": [{"option": "approved"}, {"option": "rejected"}]}, "requiredField": True}]}, "options": {}}, y=130, webhookId="approve-reply")
    f.add("Save the decision", "dataTable", 1.1, {"resource": "row", "operation": "update", "dataTableId": f.tbl(), "matchType": "allConditions", "filters": {"conditions": [{"keyName": "ref", "condition": "eq", "keyValue": "={{ $json.Reference }}"}, {"keyName": "status", "condition": "eq", "keyValue": "waiting for approval"}]}, "columns": f.fields({"draft": "={{ $json['Final reply'] }}", "status": "={{ $json.Decision }}"}), "options": {}}); yield f

    f = F("04-staff-question-assistant", "04. Staff question assistant", "staff_questions", c("question answer section quote reason asked_at", "", "found"))
    f.hook("A question arrives").settings("04p.txt", O(found=B, section=S(), quote=S(), answer=S())).code("The staff handbook", "04h.js").code("Find the right pages", "04a.js").ai("Ask the AI, using only those pages").code("Check the quote is real", "04c.js").save("Save the answer"); yield f

    f = F("05-invoice-checker", "05. Invoice checker", "invoices", c("supplier invoice_no date account result reasons", "items vat total"))
    f.hook("An invoice arrives").add("Read the PDF", "extractFromFile", 1, {"operation": "pdf", "binaryPropertyName": "invoice", "options": {}}, onError="continueRegularOutput")
    f.settings("05p.txt", O(supplier=S(), invoice_no=S(), date=S(), lines=A(O(name=S(), qty=N, unit_price=N, amount=N)), vat=N, total=N, account=S()))
    f.add("Get past invoices", "dataTable", 1.1, {"resource": "row", "operation": "get", "dataTableId": f.tbl(), "filters": {"conditions": []}, "returnAll": True}, alwaysOutputData=True, executeOnce=True)
    f.code("Tidy the text", "05a.js").ai("Ask the AI to copy the numbers").code("Do the sums", "05c.js").save("Save the result"); yield f

    f = F("06-price-quote-helper", "06. Price quote helper", "quotes", c("customer items quote check status", "total"))
    f.hook("A customer asks for a price").settings("06p.txt", O(items=A(O(code=S(), qty=I)), not_listed=A(S()), wants_discount=B)).code("The price list", "06h.js").code("Put them side by side", "06a.js").ai("Ask the AI what they want").code("Work out the price", "06c.js").save("Save it for approval"); yield f

    f = F("07-meeting-notes-to-tasks", "07. Meeting notes to tasks", "meeting_tasks", c("meeting task owner due quote check status"))
    f.hook("Meeting notes arrive").settings("07p.txt", O(tasks=A(O(task=S(), owner=S(), due=S(), quote=S())))).code("Tidy the notes", "07a.js").ai("Ask the AI to find the tasks").code("Check names, dates and quotes", "07c.js").save("Save the tasks"); yield f

    f = F("08-review-replier", "08. Review replier", "reviews", c("name review topic mood route draft check status", "stars"))
    f.hook("A new review arrives").settings("08p.txt", O(topic=S("delivery", "quality", "price", "staff", "other"), mood=S("happy", "mixed", "unhappy"), reply=S())).code("Tidy the review", "08a.js").ai("Ask the AI to draft a reply").code("Check the draft", "08c.js").save("Save it for approval"); yield f

    f = F("09-post-writer-with-fact-check", "09. Post writer with fact check", "posts", c("product text fact status check", "tries"))
    f.hook("Product facts arrive").settings("09p.txt", O(posts=A(O(fact=I, text=S()))), ("review_instructions", R("09r.txt").strip()), ("review_shape", json.dumps(O(posts=A(O(post=I, phrases=A(S()))))))).code("Write the request", "09a.js").ai("Ask the AI for three posts").code("Check the rules", "09c.js")
    f.add("Any mistakes?", "if", 2.2, {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2}, "conditions": [{"id": "1", "leftValue": "={{ $json.again }}", "rightValue": "", "operator": {"type": "boolean", "operation": "true", "singleValue": True}}], "combinator": "and"}, "options": {}})
    f.link("Any mistakes?", "Write the request", 0); f.add("Prepare the second look", "code", 2, {"jsCode": R("09b.js")}, out=1).ai("Ask the AI to look for extra claims", "$('Settings').first().json.review_instructions", "$('Settings').first().json.review_shape").code("Mark the doubtful phrases", "09s.js").save("Save them for approval"); yield f

    f = F("10-stock-watcher", "10. Stock watcher", "stock_report", c("sku name action why", "stock sold days_left order_qty"))
    f.hook("Stock and sales arrive").code("Work out what to order", "10c.js").save("Save the report"); yield f

    f = F("11-contact-list-cleaner", "11. Contact list cleaner", "clean_contacts", c("name phone email check", "merged_from"))
    f.hook("A messy list arrives").code("Clean and merge", "11c.js").save("Save the clean list"); yield f

    f = F("12-website-seo-checker", "12. Website SEO checker", "seo_reports", c("url problems new_title new_description check checked_at", "score high"))
    f.hook("A page address arrives").settings("12p.txt", O(title=S(), description=S()))
    f.add("Open the page", "httpRequest", 4.2, {"url": "={{ $('A page address arrives').first().json.body.url }}", "options": {"timeout": 20000, "response": {"response": {"responseFormat": "text"}}}}, onError="continueRegularOutput")
    f.code("Check the basics", "12a.js").ai("Ask the AI for a better title").code("Check the wording", "12c.js").save("Save the report"); yield f

if __name__ == "__main__":
    out, url, model = sys.argv[1:4]
    for f in flows(url, model):
        os.makedirs(f"{out}/{f.slug}", exist_ok=True)
        json.dump(f.json(), open(f"{out}/{f.slug}/workflow.json", "w"), indent=1, ensure_ascii=False)
        print(f.slug)
