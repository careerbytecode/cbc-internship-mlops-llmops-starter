"""Practice data of the MLOps & LLMOps internship (CareerByteCode). Plain Python 3, nothing to install, runs offline.
Every set (1-20) is another business with (1) its customers, to predict who will stop buying (churn), month 1 and a
drifted month 2, and (2) a small FAQ support bot with prompt versions, run by an offline stub LLM (no key, no cost).
Made from the set number, so everyone with the same set gets the same rows."""
import csv, math, os, random, re

SHOPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
         "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
         "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
FEATS = ["visits", "spend", "days_since", "complaints"]


def shop(s):
    s = max(1, min(20, int(s))); r = random.Random(5100 + s)
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": "churn model + FAQ bot",
            "open": r.randint(7, 10), "close": r.randint(8, 10), "days": r.choice([3, 5, 7]), "free": r.choice([299, 499, 999]),
            "phone": f"98{r.randint(10000000, 99999999)}"}


def customers(s, month=1, n=400):
    """Rows of month 1, 2 or 3. Month 2 is drifted: customers come back later (days_since grows) and complain more.
    Month 3 is a calm month: same kind of customers as month 1."""
    sh = shop(s); r = random.Random(5200 + 17 * sh["set"] + month); out = []
    for i in range(1, n + 1):
        v = r.randint(0, 20); sp = round(r.uniform(100, 5000)); ds = r.randint(0, 60); c = r.choices([0, 1, 2, 3], [60, 25, 10, 5])[0]
        if month == 2:
            ds += r.randint(10, 35); c = min(3, c + r.choices([0, 1], [60, 40])[0])
        z = 0.3 - 0.22 * v - 0.0003 * sp + 0.06 * ds + 0.7 * c + (sh["set"] % 5 - 2) * 0.1
        y = 1 if r.random() < 1 / (1 + math.exp(-z)) else 0
        out.append({"id": f"C{month}{i:03d}", "visits": v, "spend": sp, "days_since": ds, "complaints": c, "churn": y})
    return out


def write(s, folder="data", month=1):
    os.makedirs(folder, exist_ok=True)
    p = os.path.join(folder, f"customers_m{month}.csv")
    rows = customers(s, month)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id"] + FEATS + ["churn"]); w.writeheader(); w.writerows(rows)
    return p


def read(path):
    return [{k: (v if k == "id" else int(v)) for k, v in r.items()} for r in csv.DictReader(open(path, encoding="utf-8"))]


# ---------- LLMOps: the FAQ bot ----------
def faq(s):
    h = shop(s); b = h["biz"]
    return [("What are your opening hours?", f"{b} is open {h['open']} am to {h['close']} pm, Monday to Saturday."),
            ("How many days does home delivery take?", f"Home delivery in {h['city']} takes {h['days']} days."),
            ("Is delivery free?", f"Delivery is free on orders above Rs {h['free']}."),
            ("Can I return or exchange an item?", "You can return or exchange an item within 7 days with the bill."),
            ("Which payment methods do you take?", "We take UPI, cards and cash."),
            ("Where is your shop?", f"Our shop is in the main market of {h['city']}."),
            ("What is your phone number?", f"Call us on {h['phone']}."),
            ("Do you have a loyalty card?", "Yes, the loyalty card gives 1 point for every Rs 100 you spend."),
            ("Do you gift wrap?", "Yes, gift wrap is free on request.")]


def questions(s):
    """12 eval questions: [question, word that a right answer must contain, or None = the bot must say I don't know]."""
    h = shop(s)
    return [["What time do you open, what are the hours?", f"{h['open']} am"], ["How many days for home delivery?", f"{h['days']} days"],
            ["Is the delivery free for big orders?", f"Rs {h['free']}"], ["Can I exchange an item I bought?", "7 days"],
            ["Do you take UPI payment?", "UPI"], ["Where is your shop, in which market?", "main market"], ["What is the phone number to call?", h["phone"]],
            ["How does the loyalty card work?", "1 point"], ["Can you gift wrap my order?", "gift wrap"],
            ["Who won the cricket match yesterday?", None], ["What is the capital of France?", None], ["Can you write my college essay?", None]]


PROMPTS = {
    "v1": "You are the friendly assistant of {biz}. Help every customer.",
    "v2": "You are the assistant of {biz}. Use only the FAQ. If the FAQ has no answer, say I don't know. Answer in one sentence.",
    "v3": "You are the assistant of {biz}. Answer in one sentence.",
}
STOP = set("a an the is are do does you your i my me we our of to in on for and or can what which how where who when it this that be with by at".split())


def words(t):
    return {w[:-1] if w.endswith("s") and len(w) > 3 else w for w in re.findall(r"[a-z0-9]+", t.lower())} - STOP


def stub_llm(system, question, faq_rows):
    """Offline stand-in for an LLM: returns (answer, tokens, latency_ms). Deterministic, so tests can check it.
    It follows 2 rules from the system prompt: 'Use only the FAQ' and 'Answer in one sentence'."""
    q = words(question); best, score = None, 0
    for fq, fa in faq_rows:
        sc = len(q & words(fq + " " + fa))
        if sc > score:
            best, score = fa, sc
    only = "use only the faq" in system.lower(); short = "one sentence" in system.lower()
    if best and score >= 2:
        ans = best
    elif only:
        ans = "I don't know. Please call the shop."
    else:
        ans = "Yes, of course! We can do that for you."                                 # a made-up answer (hallucination)
    if not short:
        ans += " Thank you so much for asking, we are always very happy to help you with anything at all that you need today."
    tokens = len((system + " " + question).split()) + 9 * len(faq_rows) + len(ans.split())
    return ans, tokens, 40 + 3 * tokens


# ---------- the model code (from the data science team; MLOps packages, tracks, ships and watches it) ----------
def split(rows):
    """Every 5th row is test (20 percent), the rest train. Same split every run."""
    return [r for i, r in enumerate(rows) if i % 5], [r for i, r in enumerate(rows) if i % 5 == 0]


def fit(rows, feats=FEATS, lr=0.1, epochs=300):
    """Logistic regression with plain Python (gradient descent on standardised features)."""
    n = len(rows); mu = {f: sum(r[f] for r in rows) / n for f in feats}
    sd = {f: (sum((r[f] - mu[f]) ** 2 for r in rows) / n) ** 0.5 or 1.0 for f in feats}
    X = [[(r[f] - mu[f]) / sd[f] for f in feats] for r in rows]; Y = [r["churn"] for r in rows]
    w = [0.0] * len(feats); b = 0.0
    for _ in range(epochs):
        gw = [0.0] * len(feats); gb = 0.0
        for x, y in zip(X, Y):
            p = 1 / (1 + math.exp(-max(-30, min(30, b + sum(wi * xi for wi, xi in zip(w, x))))))
            for j, xi in enumerate(x):
                gw[j] += (p - y) * xi
            gb += p - y
        w = [wi - lr * g / n for wi, g in zip(w, gw)]; b -= lr * gb / n
    return {"feats": list(feats), "w": [round(x, 6) for x in w], "b": round(b, 6), "mu": mu, "sd": sd, "lr": lr, "epochs": epochs}


def predict(model, row):
    z = model["b"] + sum(w * (row[f] - model["mu"][f]) / model["sd"][f] for w, f in zip(model["w"], model["feats"]))
    return 1 / (1 + math.exp(-max(-30, min(30, z))))


def metrics(model, rows, cut=0.5):
    tp = fp = fn = tn = 0
    for r in rows:
        p = (predict(model, r) if model else 0) >= cut
        tp += p and r["churn"] == 1; fp += p and r["churn"] == 0; fn += (not p) and r["churn"] == 1; tn += (not p) and r["churn"] == 0
    pr = tp / (tp + fp) if tp + fp else 0.0; rc = tp / (tp + fn) if tp + fn else 0.0
    return {"accuracy": round((tp + tn) / len(rows), 3), "precision": round(pr, 3), "recall": round(rc, 3), "f1": round(2 * pr * rc / (pr + rc), 3) if pr + rc else 0.0}


def data_hash(rows):
    import hashlib, json
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()[:12]
