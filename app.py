from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

URLS = {
    "SG_Promotions": "https://www.12play22.com/api/v1/sg/revalidate?tag=promotions",
    "SG_HomeBanners": "https://www.12play22.com/api/v1/sg/revalidate?tag=homeBanners",
    "SG_Translations": "https://www.12play22.com/api/v1/sg/revalidate?tag=translations",
    "MY_Promotions": "https://www.12play22.com/api/v1/my/revalidate?tag=promotions",
    "MY_HomeBanners": "https://www.12play22.com/api/v1/my/revalidate?tag=homeBanners",
    "MY_Translations": "https://www.12play22.com/api/v1/my/revalidate?tag=translations",
    "TH_Promotions": "https://www.12play22.com/api/v1/th/revalidate?tag=promotions",
    "TH_HomeBanners": "https://www.12play22.com/api/v1/th/revalidate?tag=homeBanners",
    "TH_Translations": "https://www.12play22.com/api/v1/th/revalidate?tag=translations",
    "VN_Promotions": "https://www.12play22.com/api/v1/vn/revalidate?tag=promotions",
    "VN_HomeBanners": "https://www.12play22.com/api/v1/vn/revalidate?tag=homeBanners",
    "VN_Translations": "https://www.12play22.com/api/v1/vn/revalidate?tag=translations",
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/clear-cache", methods=["POST"])
def clear_cache():
    results = {}
    for name, url in URLS.items():
        try:
            r = requests.get(url, timeout=5)
            data = r.json()
            if data.get("revalidated"):
                results[name] = "Pass"
            else:
                results[name] = "Fail"
        except Exception:
            results[name] = "Fail"
    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
