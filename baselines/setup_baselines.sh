#!/usr/bin/env bash
# Install the two external repair tools used as baselines (Linux / Colab / WSL / Git Bash).
#
#   bash baselines/setup_baselines.sh
#
# ARepair (Wang et al., ICST 2019) — github.com/kaiyuanw/ARepair, fixed commit below.
#   Its Maven build targets Java 8; we compile the sources directly with javac
#   (--release 8) against its bundled Alloy 4.2 jar + Guava 25.1 + commons-cli 1.4.
# BeAFix (Gutiérrez Brida et al., ICSE 2021) — prebuilt release jar 2.8.7 from
#   github.com/saiema/BeAFix/releases (command-line class AStrykerCLI).
set -euo pipefail
cd "$(dirname "$0")"
TOOLS="$PWD/tools"
mkdir -p "$TOOLS"
MVN=https://repo1.maven.org/maven2

# ---------------- ARepair -------------------------------------------------------
AREPAIR_COMMIT=dacd87d1fa3de4017f6c415f72ab6466211e6150
if [ ! -d "$TOOLS/ARepair/build/patcher" ]; then
  echo "== ARepair: fetching sources ..."
  rm -rf "$TOOLS/ARepair"
  git clone -q https://github.com/kaiyuanw/ARepair.git "$TOOLS/ARepair"
  git -C "$TOOLS/ARepair" checkout -q "$AREPAIR_COMMIT"
  mkdir -p "$TOOLS/ARepair/deps"
  curl -fsSL -o "$TOOLS/ARepair/deps/guava.jar"       "$MVN/com/google/guava/guava/25.1-jre/guava-25.1-jre.jar"
  curl -fsSL -o "$TOOLS/ARepair/deps/commons-cli.jar" "$MVN/commons-cli/commons-cli/1.4/commons-cli-1.4.jar"
  echo "== ARepair: compiling ..."
  cd "$TOOLS/ARepair"
  find src/main/java -name '*.java' > sources.txt
  mkdir -p build
  javac -nowarn -encoding UTF-8 --release 8 \
        -cp "libs/alloy.jar:libs/aparser-1.0.jar:deps/guava.jar:deps/commons-cli.jar" \
        -d build @sources.txt
  cd - >/dev/null
fi
echo "== ARepair: OK ($TOOLS/ARepair)"

# ---------------- BeAFix -----------------------------------------------------------
if [ ! -s "$TOOLS/BeAFix-2.8.7.jar" ]; then
  echo "== BeAFix: downloading release 2.8.7 ..."
  curl -fsSL -o "$TOOLS/BeAFix-2.8.7.jar" \
       https://github.com/saiema/BeAFix/releases/download/2.8.7/BeAFix-2.8.7.jar
fi
echo "== BeAFix: OK ($TOOLS/BeAFix-2.8.7.jar)"
echo "== next:  python3 -m src.main --dataset a4f --external-baselines"
