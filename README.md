# L1 Support Provisioning Chatbot 🤖🌐

##  Project Overview
The **L1 Support Provisioning Chatbot** is an automation tool designed to streamline Level 1 (L1) network support operations. Built for support engineers, this Webex Teams chatbot allows users to execute routine device configuration changes directly from their chat interface. 

By leveraging **NETCONF** and **YANG** data models, the bot eliminates the need for manual SSH/CLI configuration. It automatically pushes the requested changes to the router's `running-config`, verifies the changes were applied successfully, and returns a real-time confirmation message to the Webex room.

##  Key Features
* **Chat-Based Provisioning:** Execute network commands (e.g., `cmd1`, `cmd2`, `cmd3`) directly via Webex Teams.
* **NETCONF Integration:** Uses the Python `ncclient` library to establish secure sessions and push XML/YANG configurations to network devices.
* **Automated Verification:** Immediately performs a `get_config` operation after every change to verify the device's `running-config`.
* **Real-Time Status Updates:** Sends "Processing," "Success," or "Error" messages back to the engineer, ensuring complete visibility.
* **Webhook Management:** Includes a custom `/fix_webhook` route to automatically clear dead Webex webhooks and register the latest ngrok tunnel.

## System Architecture
1. **User** types a command in the Webex Teams App.
2. **Webex Cloud** triggers a Webhook via HTTP POST.
3. **ngrok** tunnels the public request to the local Python Flask server.
4. **Flask (`app.py`)** parses the JSON payload and triggers the NETCONF module.
5. **NETCONF (`netconf_ops.py`)** connects to the Router on Port 830, pushes the config, and verifies it.
6. **Webex API** receives the final status from the Flask server and displays it to the User.

## Technologies Used
* **Python 3.x**
* **Flask** (Web server to receive webhooks)
* **webexteamssdk** (Webex Teams API integration)
* **ncclient** (NETCONF client for network automation)
* **ngrok** (Secure tunneling for local webhooks)
* **GitHub** (Version control and Agile Kanban board)

##  Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/YourUsername/YourRepoName.git
cd YourRepoName