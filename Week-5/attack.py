import subprocess
from pathlib import Path

base_dir = Path(__file__).resolve().parent

target = {
    # My instance
    "gruyere": "https://google-gruyere.appspot.com/463393432893327399421886927769634387580"
}

for target_name, target_url in target.items():
    subprocess.run(
        ["wapiti", "-u", target_url, "-f", "html", "-o", f"{target_name}_report.html"], 
        cwd=base_dir,
    )