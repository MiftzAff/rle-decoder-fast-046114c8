import os

indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(indir)[0]
with open(os.path.join(indir, name), "rb") as f:
    data = f.read().rstrip(b"\n")
parts = []
i = 0
n = len(data)
while i < n:
    letter = data[i:i + 1]
    i += 1
    count = 0
    while i < n and 48 <= data[i] <= 57:
        count = count * 10 + data[i] - 48
        i += 1
    parts.append(letter * count)
os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as f:
    f.write(b"".join(parts) + b"\n")
