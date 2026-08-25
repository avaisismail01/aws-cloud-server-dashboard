from flask import Flask, render_template
import psutil
import socket
import platform
import time

app = Flask(__name__)


@app.route("/")
def home():
    hostname = socket.gethostname()
    operating_system = platform.platform()

    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    memory_usage = memory.percent

    disk = psutil.disk_usage("/")
    disk_usage = disk.percent

    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = uptime_seconds / 3600

    return render_template(
    "index.html",
    hostname=hostname,
    operating_system=operating_system,
    cpu_usage=cpu_usage,
    memory_usage=memory_usage,
    disk_usage=disk_usage,
    uptime_hours=f"{uptime_hours:.2f}"
)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
