#!/usr/bin/env bash
# Installs the chess TUI system-wide:
#   - virtual environment at /lib/python-venvs/chess with the Python dependencies
#   - launcher at /usr/local/bin/chess
set -euo pipefail

# Check Dependencies (Debian/Ubuntu: uses apt-get)
check_dependency() {
    local cmd="$1" pkg="${2:-$1}"
    if command -v "$cmd" &> /dev/null || [ -x "/usr/games/$cmd" ]; then
        echo "$cmd is already installed"
        return
    fi
    read -r -p "$cmd is not installed. Install $pkg? [Y/n] " choice
    choice=${choice:-Y}
    if [[ "$choice" =~ ^[Yy]$ ]]; then
        echo "Installing $pkg"
        sudo apt-get install -y "$pkg"
    else
        echo "Stopping..."
        exit 1
    fi
}

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="/lib/python-venvs/chess"
BINARY_PATH="/usr/local/bin/chess"

check_dependency python3
check_dependency stockfish

if [ ! -d "/lib/python-venvs" ]; then
    sudo mkdir -p /lib/python-venvs
    sudo chmod 755 /lib/python-venvs
fi

if [ ! -x "$VENV_DIR/bin/python3" ]; then
    echo "Creating system-wide virtual environment..."
    if ! sudo python3 -m venv "$VENV_DIR"; then
        echo "Could not create the virtual environment. On Debian/Ubuntu: sudo apt-get install python3-venv"
        exit 1
    fi
fi

echo "Installing Python dependencies..."
sudo "$VENV_DIR/bin/python3" -m pip install --upgrade -r "$SCRIPT_DIR/requirements.txt"

echo "Installing launcher to $BINARY_PATH..."
sed "1s|.*|#!$VENV_DIR/bin/python3|" "$SCRIPT_DIR/chess" | sudo tee "$BINARY_PATH" > /dev/null
sudo chmod 755 "$BINARY_PATH"

echo "Done. Run: chess"
