import re,sys
data=sys.stdin.buffer.read()
parts=[m.group(1)*int(m.group(2)) for m in re.finditer(rb"([a-z])([0-9]+)",data)]
sys.stdout.buffer.write(b"".join(parts))
