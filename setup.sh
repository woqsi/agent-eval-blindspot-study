#!/bin/sh
# Install botcage 0.4.0 from the exact local commit into .venv in this folder.
set -eu
cd "$(dirname "$0")"
base=$(pwd -P)
ref=a3c56d367893696dc666dbff5c566de67bc4ed3a
repo=${1:-../../../oss/botcage}
rm -rf "$base/.setup/botcage"; mkdir -p "$base/.setup/botcage"
git -C "$repo" archive -o "$base/.setup/botcage.tar" "$ref"
tar -xf "$base/.setup/botcage.tar" -C "$base/.setup/botcage"
uv venv --allow-existing --python 3.11 .venv
uv pip install --python .venv/bin/python ./.setup/botcage certifi
.venv/bin/python -c 'from importlib.metadata import version; assert version("botcage") == "0.4.0"; print("botcage 0.4.0 installed")'
