#!/usr/bin/env bash
# .devcontainer/scripts/install-chrome.sh
# Installs the chrome-for-testing linux64 package and chromedriver,
# maps libasound2 -> libasound2t64 for Ubuntu 24.04.

set -euo pipefail
IFS=$'\n\t'

CHROME_VERSION="139.0.7258.66"
BASE_URL="https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64"
TMPDIR="$(mktemp -d)"
cd "$TMPDIR"

echo "==> Downloading chrome-for-testing ${CHROME_VERSION}"
curl -fsSL -O "${BASE_URL}/chrome-linux64.zip"

echo "==> Extracting"
unzip -q chrome-linux64.zip

DEPS_FILE="chrome-linux64/deb.deps"
if [[ ! -f "${DEPS_FILE}" ]]; then
  echo "ERROR: ${DEPS_FILE} not found"
  exit 1
fi

echo "==> Sanitizing ${DEPS_FILE} into plain package names"
sed -i 's/^libasound2 /libasound2t64 /g' chrome-linux64/deb.deps

echo "==> apt-get update"
sudo apt-get update -y

echo "==> Installing dependencies"
while read pkg; do
  sudo apt-get satisfy -y --no-install-recommends "${pkg}";
done < chrome-linux64/deb.deps;

DEST_DIR="/opt/chrome-for-testing-${CHROME_VERSION}"
echo "==> Moving chrome to ${DEST_DIR}"
sudo rm -rf "${DEST_DIR}"
sudo mv chrome-linux64 "${DEST_DIR}"
sudo ln -sf "${DEST_DIR}/chrome" /usr/local/bin/chrome
sudo chmod +x /usr/local/bin/chrome

echo "==> Downloading chromedriver"
curl -fsSL -O "${BASE_URL}/chromedriver-linux64.zip"
unzip -q chromedriver-linux64.zip
if [[ -f chromedriver-linux64/chromedriver ]]; then
  sudo mv chromedriver-linux64/chromedriver /usr/local/bin/chromedriver
  sudo chmod +x /usr/local/bin/chromedriver
else
  echo "ERROR: chromedriver binary missing in chromedriver-linux64.zip"
  exit 1
fi

cd /
rm -rf "$TMPDIR"

echo "All done installing chrome for testing."
