import platform
import re
import subprocess
from datetime import datetime

TARGETS = [
    "127.0.0.1",
    "1.1.1.1",
    "8.8.8.8",
]

LOG_FILE = "monitor_log.txt"


def ping_host(host, timeout_ms=1000):
    system_name = platform.system().lower()

    if system_name == "windows":
        # -n 1: إرسال حزمة واحدة فقط | -w: مهلة الانتظار بالمللي ثانية
        command = ["ping", "-n", "1", "-w", str(timeout_ms), host]
    else:
        # -c 1: حزمة واحدة | -W: مهلة الانتظار بالثواني
        timeout_sec = max(1, timeout_ms // 1000)
        command = ["ping", "-c", "1", "-W", str(timeout_sec), host]

    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=(timeout_ms / 1000) + 2,
        )
        output = completed.stdout

        if completed.returncode == 0:
            latency = extract_latency(output)
            return True, latency
        return False, None
    except subprocess.TimeoutExpired:
        return False, None


def extract_latency(output):
    # البحث عن زمن الاستجابة في مخرجات ويندوز (مثل time=12ms أو time<1ms) أو لينكس/ماك (time=12.4 ms)
    match = re.search(r"(?:time|وقت)[=<]\s*(\d+(?:\.\d+)?)\s*ms", output, re.IGNORECASE)
    if match:
        return f"{match.group(1)} ms"
    if "<1ms" in output.lower() or "<1 ms" in output.lower():
        return "<1 ms"
    return "N/A"


def write_log(line):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(line + "\n")


def run_monitor():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("-" * 55)
    print(f"Host Monitor Started at: {timestamp}")
    print("-" * 55)

    write_log(f"=== Monitor Run: {timestamp} ===")

    for target in TARGETS:
        is_online, latency = ping_host(target)
        if is_online:
            line = f"[+] {target:<15} -> ONLINE  (Latency: {latency})"
        else:
            line = f"[-] {target:<15} -> OFFLINE (No response)"

        print(line)
        write_log(line)

    print("-" * 55)
    print(f"Results saved to: {LOG_FILE}")
    print("-" * 55)


if __name__ == "__main__":
    run_monitor()