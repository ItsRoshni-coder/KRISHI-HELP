#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
[ -d node_modules ] || npm install
[ -d .venv ] || python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
[ -f .env ] || cp .env.example .env
npm start
