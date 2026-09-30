#!/bin/bash
set -e
pip install -r requirements.txt
pyinstaller --name Pacman --noconfirm \
  --add-data "assets:assets" \
  --add-data "config.json:." \
  --add-data "highscores.json:." \
  pac-man.py

cp README.md dist/Pacman/
cp instructions.txt dist/Pacman/
