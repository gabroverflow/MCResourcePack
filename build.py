import hashlib
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "pack"
OUT = ROOT / "server-pack.zip"

# Fixed timestamps keep the zip byte-identical when nothing changed, so the sha1 only moves on real edits.
FIXED_TIME = (1980, 1, 1, 0, 0, 0)

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in sorted(p for p in SRC.rglob("*") if p.is_file()):
        info = zipfile.ZipInfo(path.relative_to(SRC).as_posix(), FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        zf.writestr(info, path.read_bytes())

print(f"{OUT.name}  sha1={hashlib.sha1(OUT.read_bytes()).hexdigest()}")
