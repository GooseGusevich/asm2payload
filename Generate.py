import sys
import re
from keystone import *

if len(sys.argv) < 3:
    print("python3 Generate.py Egghunter_x86.py '\\x00\\x0a\\x25'")
    sys.exit(1)

name_payload = sys.argv[1]
assembly_file = sys.argv[2]

badchars_str  = sys.argv[3] if len(sys.argv) > 3 else ""

badchars = {int(m, 16) for m in re.findall(r"\\x([0-9a-fA-F]{1,2})", badchars_str)}

with open(assembly_file,"r") as file:
    content = file.read()

RED, RESET, BOLD = "\033[91m", "\033[0m", "\033[1m"
ks = Ks(KS_ARCH_X86, KS_MODE_32)
offset = 0
for line in content.splitlines():
    try:
        enc, _ = ks.asm(line, addr=offset)
    except Exception:
        enc = []
    enc = list(enc) if enc else []
    if any(b in badchars for b in enc):
        print(f"{RED}{BOLD}{line}{RESET}")
    else:
        print(line)
    offset += len(enc)

ks = Ks(KS_ARCH_X86, KS_MODE_32)
encoding, count = ks.asm(content)

instructions = ""
for dec in encoding:
    instructions += "\\x{0:02x}".format(int(dec)).rstrip("\n")

print(f'[+]------------------------------------------[+]')
print(name_payload, "= b\"" + instructions + "\"")
print(f'[+]------------------------------------------[+]')
print(f"[+] Payload size: {len(encoding)} bytes")
print(f'[+]----------------[BADCHARS]----------------[+]')

hits = [(i, b) for i, b in enumerate(encoding) if b in badchars]
print("[+] Clean" if not hits else
      "\n".join(f"[!] 0x{i:04x} -> \\x{b:02x}" for i, b in hits))


