#!/usr/bin/env bash
# install.sh - Set up socmed-osint-tools on Parrot OS / Debian-based Linux
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "[socmed-osint-tools] Installer"
echo "=============================="

# Detect Python
if ! command -v python3 &>/dev/null; then
    echo "[ERROR] python3 is not installed. Install it first."
    exit 1
fi

# Create virtual environment
echo "[1/4] Creating virtual environment..."
python3 -m venv "$SCRIPT_DIR/venv"

# Install dependencies
echo "[2/4] Installing Python dependencies..."
"$SCRIPT_DIR/venv/bin/pip install --upgrade pip" >/dev/null 2>&1
"$SCRIPT_DIR/venv/bin/pip install -r "$SCRIPT_DIR/requirements.txt""

# Create wrapper script in /usr/local/bin
echo "[3/4] Installing CLI wrapper to /usr/local/bin..."
cat > /usr/local/bin/socmed-osint <<WRAPPER
#!/usr/bin/env bash
exec "$SCRIPT_DIR/venv/bin/python" -m socmed_osint "\$@"
WRAPPER
chmod +x /usr/local/bin/socmed-osint

echo "[4/4] Verifying installation..."
socmed-osint --list-platforms

echo ""
echo "Installation complete!"
echo "Run: socmed-osint <username>"
echo "Example: socmed-osint jp.fabrigas"
