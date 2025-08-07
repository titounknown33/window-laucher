import os
import time
import psutil
import cpuinfo
import GPUtil
import wmi
from flask import Flask, flash, redirect, url_for, render_template_string, jsonify
import win32gui
import win32process
import sys

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Needed for flashing

HTML_TEMPLATE = """
<html>
<head>
    <title>Remote Launcher</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            background: #f6f8fa;
            font-family: 'Segoe UI', Arial, sans-serif;
            margin: 0;
            padding: 0;
            min-height: 100vh;
        }
        .container {
            margin: 48px auto 0 auto;
            background: #fff;
            border-radius: 18px;
            box-shadow: 0 4px 24px rgba(0,0,0,0.10);
            padding: 32px 24px 90px 24px;
            width: 95%;
            max-width: 420px;
        }
        h1 {
            font-size: 2.1rem;
            margin-bottom: 28px;
            color: #222;
            letter-spacing: 1px;
        }
        .app-list {
            display: flex;
            flex-direction: column;
            gap: 18px;
            margin-bottom: 32px;
        }
        .app-card {
            display: flex;
            align-items: center;
            background: #f2f4f8;
            border-radius: 12px;
            padding: 10px 14px;
            box-shadow: 0 1px 4px rgba(0,0,0,0.04);
            gap: 14px;
        }
        .app-icon {
            width: 38px;
            height: 38px;
            border-radius: 8px;
            background: #e6eaf0;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            margin-right: 8px;
        }
        .app-name {
            flex: 1;
            font-size: 1.08rem;
            font-weight: 500;
            color: #222;
        }
        .app-actions {
            display: flex;
            gap: 8px;
        }
        .app-btn {
            padding: 7px 18px;
            border-radius: 8px;
            border: none;
            font-size: 1rem;
            font-weight: 500;
            cursor: pointer;
            background: #eaf3ff;
            color: #007aff;
            border: 1.5px solid #007aff;
            transition: background 0.18s, color 0.18s;
        }
        .app-btn.danger {
            background: #ffeaea;
            color: #ff3b30;
            border: 1.5px solid #ff3b30;
        }
        .app-btn:active {
            background: #dbefff;
        }
        .app-btn.danger:active {
            background: #ffd6d6;
        }
        .stats-panel {
            background: #f2f4f8;
            border-radius: 12px;
            padding: 18px 16px;
            margin-bottom: 32px;
            font-size: 1.05rem;
            color: #222;
            box-shadow: 0 1px 4px rgba(0,0,0,0.04);
        }
        .stats-panel b {
            color: #007aff;
        }
        .stats-row {
            margin-bottom: 7px;
        }
        .running-apps {
            margin-top: 32px;
        }
        .running-apps ul {
            padding-left: 0;
            margin: 0;
            list-style: none;
        }
        .running-apps li {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 7px 0;
            border-bottom: 1px solid #e6eaf0;
        }
        .kill-btn {
            padding: 4px 14px;
            border-radius: 7px;
            background: #ffeaea;
            color: #ff3b30;
            border: 1.2px solid #ff3b30;
            font-size: 0.97rem;
            cursor: pointer;
            transition: background 0.18s;
        }
        .kill-btn:active {
            background: #ffd6d6;
        }
        .flash {
            background: #e0f7fa;
            color: #00796b;
            border-radius: 8px;
            padding: 12px;
            margin-bottom: 20px;
            font-size: 1rem;
            box-shadow: 0 1px 4px rgba(0,0,0,0.05);
        }
        .bottom-bar {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100vw;
            background: #fff;
            box-shadow: 0 -2px 12px rgba(0,0,0,0.08);
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            padding: 16px 0 24px 0;
            z-index: 100;
        }
        .bottom-bar .button {
            width: auto;
            margin: 0;
            padding: 14px 28px;
            font-size: 1rem;
            border-radius: 24px;
            min-width: unset;
            box-shadow: 0 2px 8px rgba(0,122,255,0.08);
        }
        .button {
            background: #007aff;
            color: #fff;
            border: none;
            font-weight: 600;
            transition: background 0.2s;
            text-decoration: none;
        }
        .button.danger {
            background: #ff3b30;
        }
        .button:active {
            background: #005ecb;
        }
        .button.danger:active {
            background: #c1271a;
        }
    </style>
</head>
<body>
    <div class="container">
        {% with messages = get_flashed_messages() %}
          {% if messages %}
            {% for message in messages %}
              <div class="flash">{{ message }}</div>
            {% endfor %}
          {% endif %}
        {% endwith %}
        <h1>Remote Launcher</h1>
        <div class="app-list">
            <div class="app-card">
                <div class="app-icon"><img src="/static/chrome.png" alt="Chrome" style="width:28px;height:28px;"></div>
                <div class="app-name">Chrome</div>
                <div class="app-actions">
                    <form action="/open-chrome" method="get" style="display:inline;">
                        <button class="app-btn" type="submit">Open</button>
                    </form>
                    <form action="/close-chrome" method="get" style="display:inline;">
                        <button class="app-btn danger" type="submit">Close</button>
                    </form>
                </div>
            </div>
            <div class="app-card">
                <div class="app-icon"><img src="/static/oncehuman.png" alt="OnceHuman" style="width:28px;height:28px;"></div>
                <div class="app-name">OnceHuman</div>
                <div class="app-actions">
                    <form action="/open-oncehuman" method="get" style="display:inline;">
                        <button class="app-btn" type="submit">Open</button>
                    </form>
                </div>
            </div>
            <div class="app-card">
                <div class="app-icon"><img src="/static/deltaforce.png" alt="Delta Force" style="width:28px;height:28px;"></div>
                <div class="app-name">Delta Force</div>
                <div class="app-actions">
                    <form action="/open-deltaforce" method="get" style="display:inline;">
                        <button class="app-btn" type="submit">Open</button>
                    </form>
                </div>
            </div>
        </div>
        <div class="stats-panel" id="stats">
            <!-- Stats will be loaded here -->
        </div>
        <div class="running-apps">
            <h2 style="margin-top:0;">Running Apps</h2>
            <ul>
            {% for proc in processes %}
                <li>
                    <span>{{ proc }}</span>
                    <a href="/kill-process/{{ proc }}" class="kill-btn">Kill</a>
                </li>
            {% endfor %}
            </ul>
        </div>
    </div>
    <div class="bottom-bar">
        <a href='/shutdown-pc' class="button danger">Shutdown PC</a>
        <a href='/reboot-pc' class="button danger">Reboot PC</a>
        <a href='/lock-pc' class="button">Lock PC</a>
    </div>
    <script>
    function updateStats() {
        fetch('/stats').then(r => r.json()).then(data => {
            let gpuInfo = "";
            if (data.gpus && data.gpus.length > 0) {
                data.gpus.forEach(gpu => {
                    gpuInfo += `<div class="stats-row"><b>GPU:</b> ${gpu.name} | ${gpu.clock ?? 'N/A'} MHz | Temp: ${gpu.temperature ?? 'N/A'}°C</div>`;
                });
            } else {
                gpuInfo = "<div class='stats-row'><b>GPU:</b> N/A</div>";
            }
            document.getElementById('stats').innerHTML = `
                <div class="stats-row"><b>CPU:</b> ${data.cpu_percent}% | ${data.cpu_clock} MHz | Temp: ${data.cpu_temp ?? 'N/A'}°C</div>
                <div class="stats-row"><b>RAM:</b> ${data.ram_used} / ${data.ram_total} MB (${data.ram_percent}%)</div>
                ${gpuInfo}
            `;
        });
    }
    setInterval(updateStats, 3000);
    updateStats();
    </script>
</body>
</html>
"""

# -------------------- ROUTES --------------------

@app.route("/")
def home():
    processes = set()
    def enum_window_callback(hwnd, _):
        if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            try:
                p = psutil.Process(pid)
                processes.add(p.name())
            except Exception:
                pass
    win32gui.EnumWindows(enum_window_callback, None)
    processes = sorted(processes)
    return render_template_string(HTML_TEMPLATE, processes=processes)

@app.route("/open-chrome")
def open_chrome():
    os.system("start chrome.exe")
    flash("Chrome launched!")
    return redirect(url_for("home"))

@app.route("/close-chrome")
def close_chrome():
    os.system("taskkill /F /IM chrome.exe")
    flash("Chrome closed!")
    return redirect(url_for("home"))

@app.route("/open-oncehuman")
def open_oncehuman():
    os.system("start steam://rungameid/2139460")
    flash("OnceHuman launched!")
    return redirect(url_for("home"))

@app.route("/open-deltaforce")
def open_deltaforce():
    os.system("start steam://rungameid/2507950")
    flash("Delta Force launched!")
    return redirect(url_for("home"))

@app.route("/shutdown-pc")
def shutdown_pc():
    flash("Shutting down PC...")
    os.system("shutdown /s /t 0")
    return redirect(url_for("home"))

@app.route("/reboot-pc")
def reboot_pc():
    flash("Rebooting PC...")
    os.system("shutdown /r /t 0")
    return redirect(url_for("home"))

@app.route("/lock-pc")
def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    flash("PC has been locked.")
    return redirect(url_for("home"))

@app.route("/kill-process/<proc_name>")
def kill_process(proc_name):
    killed = False
    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'] == proc_name:
                proc.kill()
                killed = True
        except Exception:
            continue
    if killed:
        flash(f"{proc_name} killed!")
    else:
        flash(f"Could not kill {proc_name}.")
    return redirect(url_for("home"))

@app.route("/stats")
def stats():
    cpu_percent = psutil.cpu_percent(interval=0.5)
    cpu_info = cpuinfo.get_cpu_info()
    cpu_clock = psutil.cpu_freq().current if psutil.cpu_freq() else 0

    ram = psutil.virtual_memory()
    ram_total = ram.total // (1024 * 1024)
    ram_used = ram.used // (1024 * 1024)
    ram_percent = ram.percent

    # HWInfo64: No direct API for temps/clocks, so set to None
    cpu_temp = None

    # GPU (list all detected GPUs)
    gpus = []
    for gpu in GPUtil.getGPUs():
        gpus.append({
            "name": gpu.name,
            "clock": getattr(gpu, "clock", None),
            "temperature": getattr(gpu, "temperature", None)
        })

    return jsonify({
        "cpu_percent": cpu_percent,
        "cpu_clock": cpu_clock,
        "cpu_temp": cpu_temp,
        "ram_total": ram_total,
        "ram_used": ram_used,
        "ram_percent": ram_percent,
        "gpus": gpus,
    })

# -------------------- MAIN --------------------

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)