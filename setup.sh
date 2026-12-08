#!/usr/bin/env bash
# One-step setup for Google Colab / Linux:
#   Java 17+, Alloy Analyzer 6.2 (./alloy.jar), Python dependencies.
#
#   bash setup.sh
#
# After this, no ALLOY_JAR variable is needed: the code uses ./alloy.jar by default.
set -euo pipefail
cd "$(dirname "$0")"

ALLOY_URL="https://github.com/AlloyTools/org.alloytools.alloy/releases/download/v6.2.0/org.alloytools.alloy.dist.jar"

java_major() {
  java -version 2>&1 | grep -oE 'version "[0-9]+' | grep -oE '[0-9]+$' || echo 0
}

# 1) Java 17+
if ! command -v java >/dev/null || [ "$(java_major)" -lt 17 ]; then
  echo "== installing Java 17 ..."
  SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
  $SUDO apt-get update -qq
  $SUDO apt-get install -y -qq openjdk-17-jre-headless >/dev/null
fi
echo "== Java $(java_major): OK"

# 2) Alloy Analyzer 6.2
if [ ! -s alloy.jar ]; then
  echo "== downloading Alloy 6.2.0 ..."
  curl -fsSL --retry 3 -o alloy.jar "$ALLOY_URL"
fi
java -Djava.awt.headless=true -jar alloy.jar version 2>/dev/null | tail -1 | sed 's/^/== Alloy /'

# 3) Python packages
python3 -m pip install -q -r requirements.txt
echo "== Python packages: OK"
echo "== ready. Next:  python3 -m src.main --prepare"
