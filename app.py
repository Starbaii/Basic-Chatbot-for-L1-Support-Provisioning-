# app.py
from flask import Flask, request
from webexteamssdk import WebexTeamsAPI
from config import WEBEX_TOKEN
import netconf_ops
import requests 

app = Flask(__name__)
api = WebexTeamsAPI(access_token=WEBEX_TOKEN)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    
    message_id = data['data']['id']
    message = api.messages.get(message_id)
    
    text = message.text.replace('@DEVASC', '').strip().lower()
    room_id = message.roomId

    if "processing" in text or "successful" in text or "unknown command" in text or "error executing" in text:
        return '', 200

   
    try:
        if text == 'cmd1':
            api.messages.create(roomId=room_id, text="⏳ Processing CMD1 (Change Interface Description)...")
            result = netconf_ops.cmd1_change_description()
            api.messages.create(roomId=room_id, text=f"✅ CMD1 Successful!\nVerified Config:\n```xml\n{str(result)[:500]}\n```")
            
        elif text == 'cmd2':
            api.messages.create(roomId=room_id, text="⏳ Processing CMD2 (Create Loopback)...")
            result = netconf_ops.cmd2_create_loopback()
            api.messages.create(roomId=room_id, text=f"✅ CMD2 Successful!\nVerified Config:\n```xml\n{str(result)[:500]}\n```")
            
        elif text == 'cmd3':
            api.messages.create(roomId=room_id, text="⏳ Processing CMD3 (Disable Interface)...")
            result = netconf_ops.cmd3_disable_interface()
            api.messages.create(roomId=room_id, text=f"✅ CMD3 Successful!\nVerified Config:\n```xml\n{str(result)[:500]}\n```")
            
        else:
            api.messages.create(roomId=room_id, text="❓ Unknown command.\nPlease type:\n`cmd1` - Change Description\n`cmd2` - Create Loopback\n`cmd3` - Disable Interface")
            
    except Exception as e:
        api.messages.create(roomId=room_id, text=f"❌ Error executing command:\n`{str(e)}`")

    return '', 200

@app.route('/fix_webhook', methods=['GET'])
def fix_webhook():
    headers = {"Authorization": f"Bearer {WEBEX_TOKEN}", "Content-Type": "application/json"}
    res = requests.get("https://webexapis.com/v1/webhooks", headers=headers)
    webhooks = res.json().get("items", [])
    for w in webhooks:
        requests.delete(f"https://webexapis.com/v1/webhooks/{w['id']}", headers=headers)
        
    ngrok_url = "https://splashing-veggie-overcrowd.ngrok-free.dev/webhook"
    res = requests.post(
        "https://webexapis.com/v1/webhooks",
        headers=headers,
        json={"name": "L1 Bot", "targetUrl": ngrok_url, "resource": "messages", "event": "created"}
    )
    return f"Deleted old ones. New response: {res.text}", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)