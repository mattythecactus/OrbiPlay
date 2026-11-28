#!/bin/sh
# make-gp4.sh <out.gp4> <content-id> <pkgdir>
# PacBrew create-gp4 takes --files (space-separated relative paths), not --path.
# Lists every file under pkgdir (sorted, deterministic) and builds the .gp4.
OUT="$1"; CID="$2"; DIR="$3"
cd "$DIR" || exit 1
FILES=$(find . -type f ! -name "*.gp4" | sed "s|^\./||" | sort | tr "\n" " ")
/home/matt/pacbrew/opt/pacbrew/ps4/openorbis/bin/linux/create-gp4 -out "$OUT" --content-id "$CID" --files "$FILES"
# create-gp4 rootdir template omits dirs like skin/ -> PkgTool crashes; fix it.
python3 /home/matt/orbibuild/fix-gp4-rootdir.py "$OUT"
