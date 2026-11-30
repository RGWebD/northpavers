#!/bin/bash
# rebuild site, copy into deploy clone (keeps .git), include generator sources (no processed images duplicated)
set -e
cd /workspace/northpavers-gen
python3 build.py /workspace/northpavers-site >/dev/null
D=/workspace/northpavers-deploy
find $D -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a /workspace/northpavers-site/. $D/
mkdir -p $D/generator/logo
cp *.py *.sh site.css site.js $D/generator/; cp logo/*.py $D/generator/logo/
echo synced
