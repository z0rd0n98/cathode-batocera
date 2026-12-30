#!/usr/bin/env python3
"""Generate the Batocera-specific theme files for Cathode.

Reads colour schemes and font sizes from batocera/source/es-de-base.xml (the original ES-DE base.xml) (single source of
truth) and writes batocera/colors/*.xml, batocera/fontsizes/*.xml and one
<system>/theme.xml per Batocera system name.  Re-run after editing it.
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "batocera")
base = open(os.path.join(B, "source", "es-de-base.xml"), encoding="utf-8").read()

LABELS = {
    "classic-red": "Classic (Red)", "classic-blue": "Classic (Blue)",
    "classic-yellow": "Classic (Yellow)", "cyber-alpha": "Cyber Neon",
    "cyber-beta": "Cyber Teal", "dark": "Resident Eerie", "Nautical": "Nautical",
    "Grape": "Grape", "Gameboy": "Gameboy", "xbox": "Xbox Live",
    "Virtualboy": "Virtualboy", "OrangeCathode": "Orange Phosphor",
}
KEEP = ["highlightColor", "baseColor", "subColor", "transColor", "gifColor",
        "counterColor", "selColor", "contColor", "lineColor", "clock2",
        "vidColor", "vidSat", "arcadeLogo", "consoleLogo", "computerLogo",
        "scrollSound", "selectSound", "backSound", "launchSound", "favSound",
        "sysbrowseSound", "quicksysselectSound"]

def write(path, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)

# Colour sets
os.makedirs(os.path.join(B, "colors"), exist_ok=True)
for old in glob.glob(os.path.join(B, "colors", "*.xml")):
    os.remove(old)
color_includes = []
for m in re.finditer(r'<colorScheme name="([^"]+)">(.*?)</colorScheme>', base, re.S):
    name, body = m.group(1), m.group(2)
    if name not in LABELS:
        continue
    vals = dict(re.findall(r"<([A-Za-z0-9-]+)>([^<]*)</\1>", body))
    lines = []
    for k in KEEP:
        v = vals.get(k, "").strip()
        if k.endswith("Sound"):
            v = v.replace("./_inc/", "./../_inc/")  # file lives in batocera/colors
        lines.append(f"        <{k}>{v}</{k}>")
    write(os.path.join(B, "colors", f"{name}.xml"),
          "<theme>\n    <formatVersion>7</formatVersion>\n    <variables>\n"
          + "\n".join(lines) + "\n    </variables>\n</theme>\n")
    color_includes.append((name, LABELS[name]))

# Font sizes
fonts = []
for m in re.finditer(r'<fontSize name="([^"]+)">\s*<variables>(.*?)</variables>', base, re.S):
    name, body = m.group(1), m.group(2)
    vals = re.findall(r"<([A-Za-z0-9-]+)>([^<]*)</\1>", body)
    lines = "\n".join(f"        <{k}>{v.strip()}</{k}>" for k, v in vals)
    write(os.path.join(B, "fontsizes", f"{name}.xml"),
          "<theme>\n    <formatVersion>7</formatVersion>\n    <variables>\n"
          + lines + "\n    </variables>\n</theme>\n")
    fonts.append(name)

# Subset declarations (included by the root theme.xml)
sub = ["<theme>", "    <formatVersion>7</formatVersion>",
       '    <subset name="colorset" displayName="Color scheme">']
for n, l in color_includes:
    sub.append(f'        <include name="{n}" displayName="{l}">./colors/{n}.xml</include>')
sub.append("    </subset>")
sub.append('    <subset name="fontsize" displayName="Font size">')
for n in ["medium", "large", "small"]:
    if n in fonts:
        sub.append(f'        <include name="{n}" displayName="{n.capitalize()}">./fontsizes/{n}.xml</include>')
sub.append("    </subset>")
sub.append("</theme>\n")
write(os.path.join(B, "subsets.xml"), "\n".join(sub))

# Per-system folders.  Batocera system name -> Cathode artwork name.
ALIASES = {
    "3ds": "n3ds", "amiga500": "amiga", "amigacdtv": "cdtv", "cdi": "cdimono1",
    "gamecube": "gc", "jaguar": "atarijaguar", "jaguarcd": "atarijaguarcd",
    "lynx": "atarilynx", "sg1000": "sg-1000", "thomson": "to8", "trs80": "trs-80",
    "wswan": "wonderswan", "wswanc": "wonderswancolor", "prboom": "doom",
    "uzdoom": "doom", "c20": "vic20", "cplus4": "plus4", "oricatmos": "oric",
    "xegs": "atarixe", "videopacplus": "videopac", "dragon64": "dragon32",
    "quake2": "quake", "quake3": "quake", "snes-msu1": "snes",
    "sgb-msu1": "gb", "megadrive-msu": "megadrive", "gb2players": "gb",
    "gbc2players": "gbc", "windows_installers": "windows", "singe": "laserdisc",
    "favorites": "auto-favorites", "lastplayed": "auto-lastplayed",
    "all": "auto-allgames", "allgames": "auto-allgames",
    "collections": "custom-collections",
    # Arcade boards Batocera lists as separate systems
    **{k: "arcade" for k in [
        "cave3rd", "gaelco", "hikaru", "lindbergh", "chihiro", "rawthrills",
        "systemsp", "tecmotps", "model1", "namco10", "namco11", "namco12",
        "namco22", "namco2x6", "namco3xx", "konami573", "konamigq", "konamigv",
        "konamitwinkle", "taitofx1", "taitognet", "zn1", "zn2"]},
}
assets = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "_inc/systems/logos"))}
assets.discard("default")
systems = {a: a for a in assets}
systems.update(ALIASES)
for sysname, art in sorted(systems.items()):
    meta = art if os.path.exists(os.path.join(ROOT, "_inc/systems/system-metadata", art + ".xml")) else "_default"
    write(os.path.join(ROOT, sysname, "theme.xml"),
          "<!-- Generated by batocera/generate.py -->\n<theme>\n"
          "    <formatVersion>7</formatVersion>\n"
          f"    <variables>\n        <art>{art}</art>\n    </variables>\n"
          f"    <include>./../_inc/systems/system-metadata/{meta}.xml</include>\n"
          "    <include>./../batocera/main.xml</include>\n</theme>\n")
print(f"{len(color_includes)} color sets, {len(fonts)} font sizes, {len(systems)} systems")
