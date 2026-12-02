#!/bin/sh
# Đóng gói skill thành dist/viet-human-writing.zip để tải lên Claude.ai (Settings > Capabilities > Skills).
set -e
cd "$(dirname "$0")/.."
rm -rf dist && mkdir -p dist/viet-human-writing
cp -R SKILL.md examples.md LICENSE references dist/viet-human-writing/
cd dist && zip -qr viet-human-writing.zip viet-human-writing && rm -rf viet-human-writing
echo "dist/viet-human-writing.zip"
