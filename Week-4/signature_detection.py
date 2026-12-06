# Section 3 - Signature-Based Malware Detection
import os

signatures = ["eval", "base64_decode", "socket_connect", "exec", "import os"]


file_path = "files"

def detect_malware(file_path: str) -> None:
    for file in os.listdir(file_path):

        if file.startswith("."):
            continue

        path = os.path.join(file_path, file)
        with open(path, "r") as fh:
            content = fh.read()
            found = False

            for signature in signatures:
                if signature in content:
                    print(f"{file}: Potential malware detected! Signature '{signature}' found.")
                    found = True
                    break
            
                else:
                    continue

            if not found:
                print(f"No malware detected in {file}.")


detect_malware(file_path)