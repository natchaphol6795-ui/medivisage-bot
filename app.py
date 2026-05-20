from flask import Flask, request, jsonify
import http.client
import json
import os
import ssl

app = Flask(__name__)

CHANNEL_ACCESS_TOKEN = os.environ.get("CHANNEL_ACCESS_TOKEN", "")
YOUR_USER_ID = os.environ.get("YOUR_USER_ID", "")

def send_line_message(hook: str, script: str, topic: str = ""):
    divider = "─" * 30
    message_text = f"""🎬 คอนเทนต์ใหม่ — Medivisage
{divider}
📌 {topic}

🔴 HOOK
"{hook}"

{divider}

📝 สคริปต์
{script}

{divider}
✅ โดย ติ๊ก Content Creator"""

    payload = json.dumps({
        "to": YOUR_USER_ID,
        "messages": [{"type": "text", "text": message_text}]
    })

    context = ssl.create_default_context()
    conn = http.client.HTTPSConnection("api.line.me", context=context)
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {CHANNEL_ACCESS_TOKEN}"
    }
    conn.request("POST", "/v2/bot/message/push", payload, headers)
    res = conn.getresponse()
    data = res.read()
    conn.close()
    return res.status == 200, res.status, data.decode("utf-8")

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Medivisage Bot running 24/7 ✅"})

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data"}), 400

    hook = data.get("hook", "")
    script = data.get("script", "")
    topic = data.get("topic", "")

    if not hook or not script:
        return jsonify({"error": "hook and script are required"}), 400

    success, status_code, response_body = send_line_message(
        hook=hook, script=script, topic=topic
    )

    if success:
        return jsonify({"status": "success", "message": "ส่ง Line สำเร็จแล้วครับ!"})
    else:
        return jsonify({
            "status": "error",
            "code": status_code,
            "detail": response_body
        }), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
