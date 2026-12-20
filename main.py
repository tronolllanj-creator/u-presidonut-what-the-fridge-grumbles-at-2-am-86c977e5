import os

TEXT = "I logged your sigh at 2:07. I am playing it on repeat whenever the microwave beeps, so it cannot go to sleep feeling forgiven."

content = TEXT + "\n"

if not (1 <= len(content) <= 139 and content.strip()):
    raise ValueError("content validation failed")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.sep.join([out_dir, "entry.txt"]), "w", encoding="utf-8") as fh:
    fh.write(content)

if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(content)
    except Exception:
        pass

print(os.path.join(out_dir, "entry.txt"), "chars:", len(content))
