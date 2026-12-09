import glob
import sys

files = glob.glob("**/panel-samsung-s6e3fc3_6a.c", recursive=True)
if not files:
    print("ERROR: panel-samsung-s6e3fc3_6a.c not found!")
    sys.exit(1)

path = files[0]
print(f"Patching {path} for 90Hz...")

with open(path, "r") as f:
    src = f.read()

replacements = [
    ("static const u8 freq_update[] = { 0xF7, 0x0F };",
     "static const u8 freq_update[] = { 0xF7, 0x0A };"),
    ("EXYNOS_DSI_CMD_SEQ(0xB0, 0x00, 0x28, 0xF2),",
     "EXYNOS_DSI_CMD_SEQ(0xB0, 0x00, 0x27, 0xF2),"),
    ("(vrefresh == 90) ? 0x08 : 0x00",
     "(vrefresh == 90) ? 0x10 : 0x00"),
    (".te_idle_us = 1000,",
     ".te_idle_us = 700,"),
    ("/* 1080x2400 @ 60Hz */",
     "/* 1080x2400 @ 90Hz */"),
    (".clock = 168498,",
     ".clock = 252747,"),
    (".vblank_usec = 120,",
     ".vblank_usec = 120,\n\t\t\t.te_usec = 140,"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)
        print(f"Applied: {old} -> {new}")
    else:
        print(f"WARNING: Pattern not found: {old}")

with open(path, "w") as f:
    f.write(src)

print("Done patching panel-samsung-s6e3fc3_6a.c")
