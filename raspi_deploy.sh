#!/usr/bin/env bash
set -e

# rough script to prep raspberry pi

sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip

python3 -m venv venv
. venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

echo "to run:"
echo "  . venv/bin/activate"
echo "  uvicorn api:app --host 0.0.0.0 --port 8080"
