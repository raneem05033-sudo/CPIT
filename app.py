import os
import random
from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

clicked_count = 0
skipped_count = 0

ads = [
    {
        "id": 0,
        "brand": "PrizeHub",
        "title": "Congratulations! You won a new phone",
        "text": "You are our 1,000,000th visitor. Claim your reward in the next 5 minutes.",
        "button": "Claim Now",
        "signs": [
            "You never entered any giveaway or competition.",
            "A countdown timer pressures you to act without thinking.",
            "The offer sounds too good to be true.",
        ],
    },
    {
        "id": 1,
        "brand": "SecureBank Alerts",
        "title": "Your bank account has been suspended",
        "text": "Unusual activity detected. Verify your card details now to avoid lock.",
        "button": "Verify Account",
        "signs": [
            "Official banks do not ask for card details through random ads.",
            "Fear and urgency are classic phishing tactics.",
            "The sender name is generic rather than an official channel.",
        ],
    },
    {
        "id": 2,
        "brand": "QuickInvest Pro",
        "title": "Turn 500 SAR into 10,000 SAR in a week",
        "text": "Guaranteed profit with zero risk. Join thousands of users today.",
        "button": "Start Investing",
        "signs": [
            "No legitimate investment guarantees high returns.",
            "Zero-risk promises are a major scam red flag.",
            "Vague claims of popularity lack real verification.",
        ],
    },
]


def count_total_signs():
    total_signs = 0
    for ad in ads:
        total_signs += len(ad["signs"])
    return total_signs


def get_safe_ad(ad_id):
    if ad_id < 0 or ad_id >= len(ads):
        return ads[0]
    return ads[ad_id]


@app.route("/")
def home():
    total_signs = count_total_signs()
    return render_template("index.html", page="home", total_signs=total_signs)


@app.route("/simulation")
def simulation():
    ad = random.choice(ads)
    print("Showing ad:", ad["brand"])
    return render_template("index.html", page="simulation", ad=ad)


@app.route("/clicked/<int:ad_id>")
def clicked(ad_id):
    global clicked_count
    clicked_count = clicked_count + 1
    ad = get_safe_ad(ad_id)
    print("Clicked ad:", ad["brand"], "| Clicks:", clicked_count)
    return render_template("index.html", page="warning", ad=ad)


@app.route("/skipped")
def skipped():
    global skipped_count
    skipped_count = skipped_count + 1
    print("Ignored ad | Skips:", skipped_count)
    return redirect(url_for("results", safe="1"))


@app.route("/results")
def results():
    total = clicked_count + skipped_count
    if total == 0:
        click_rate = 0
        safe_rate = 0
    else:
        click_rate = round((clicked_count / total) * 100, 1)
        safe_rate = round((skipped_count / total) * 100, 1)

    safe_flag = request.args.get("safe")
    total_signs = count_total_signs()
    return render_template(
        "index.html",
        page="results",
        total=total,
        clicked=clicked_count,
        skipped=skipped_count,
        click_rate=click_rate,
        safe_rate=safe_rate,
        safe_flag=safe_flag,
        total_signs=total_signs,
    )


@app.route("/reset")
def reset():
    global clicked_count, skipped_count
    clicked_count = 0
    skipped_count = 0
    print("Counters reset")
    return redirect(url_for("results"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
