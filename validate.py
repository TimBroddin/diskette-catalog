"""Offline checks for the catalog. No game downloads are performed."""
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

formats = {"dos": ".zip", "msx": (".rom", ".zip"), "c64": ".prg", "atari800": (".atr", ".xex"),
           "amiga": ".adf", "spectrum": (".tap", ".z80")}
ids = set()


def check(ok, field):
    if not ok:
        raise SystemExit(f"{slug}: invalid {field}")


games = json.loads(Path("GameCatalog.json").read_text(encoding="utf-8"))
for game in games:
    slug = game["id"]
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) and slug not in ids, "id")
    ids.add(slug)
    for field in ("title", "author", "symbol", "description", "dutch"):
        check(isinstance(game[field], str) and game[field].strip(), field)
    check(not re.search(r"[/\\:#]", game["title"]), "filename")
    machine = game["machine"]
    check(machine in formats, "machine")
    url = urlsplit(game["url"])
    check(url.scheme == "https" and url.hostname and not url.username and not url.password, "url")
    check(url.path.lower().endswith(formats[machine]), "format")
    if "source" in game:
        source = urlsplit(game["source"])
        check(source.scheme == "https" and source.hostname and not source.username and not source.password, "source")
    check(("member" in game) == (machine == "msx" and url.path.lower().endswith(".zip")), "member")
    if "member" in game:
        member = game["member"]
        check(member["path"].lower().endswith(".rom") and "\\" not in member["path"]
              and not {"", ".", ".."}.intersection(member["path"].split("/")), "cartridge path")
        size = member["bytes"]
        check(type(size) is int and 8192 <= size <= 8388608 and size % 8192 == 0, "cartridge size")
        check(re.fullmatch("[0-9a-f]{64}", member["sha256"]), "cartridge digest")
    check(isinstance(game["bytes"], int) and game["bytes"] > 0, "bytes")
    check(re.fullmatch("[0-9a-f]{64}", game["sha256"]), "sha256")
    check(game["edition"] in {"Freeware", "Public domain", "Open source", "Shareware"}, "edition")
    check(("program" in game) == (machine == "dos"), "program")
    if "featured" in game:
        check(machine == "dos" and game["edition"] == "Shareware" and game["featured"] is True, "featured")
    if "installer" in game:
        recipe = game["installer"]
        check(machine == "dos" and recipe["kind"] in {"jazz", "apogee", "deice", "duke3d", "raptor", "epicPinball"}, "installer")
        check(re.fullmatch("[0-9a-f]{16}", recipe["completion"]), "completion")
    if "amiga1200" in game:
        check(machine == "amiga" and type(game["amiga1200"]) is bool, "amiga1200")
    check(("tape" in game) == (machine == "spectrum" and url.path.lower().endswith(".tap")), "tape")
    if "tape" in game:
        check(type(game["tape"].get("systemVariables", False)) is bool, "systemVariables")
        check(23296 <= game["tape"]["entry"] <= 65535, "entry")
    for kind in ("installer", "tape"):
        if kind in game:
            check(re.fullmatch("[0-9a-f]{64}", game[kind]["installedSHA256"]), kind)
    shot = Path("GameScreenshots") / (slug + ".png")
    check(shot.is_file() and not shot.is_symlink() and shot.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "screenshot")

if not ids or {p.name for p in Path("GameScreenshots").iterdir()} != {s + ".png" for s in ids}:
    raise SystemExit("Unmatched screenshot or empty catalog")
print(f"Verified {len(ids)} entries and screenshots.")
