#!/bin/bash
set -e

SERVICE_NAME="health-check"
APP_DIR="/opt/health-check"
VENV_DIR="$APP_DIR/venv"
SERVICE_FILE="/etc/systemd/system/${SERVICE_NAME}.service"
TIMER_FILE="/etc/systemd/system/${SERVICE_NAME}.timer"

echo "Creating application directory..."
sudo mkdir -p $APP_DIR

echo "Copying application files..."
sudo cp health_check.py config.yaml requirements.txt $APP_DIR/
sudo chmod +x $APP_DIR/health_check.py

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating Python virtual environment..."
  sudo python3 -m venv $VENV_DIR
fi

echo "Installing dependencies..."
sudo $VENV_DIR/bin/pip install --upgrade pip
sudo $VENV_DIR/bin/pip install -r $APP_DIR/requirements.txt

if [ ! -f "$APP_DIR/state.txt" ]; then
  echo "Creating initial state file..."
  echo "OK" | sudo tee $APP_DIR/state.txt > /dev/null
  sudo chmod 644 $APP_DIR/state.txt
fi

echo "Creating systemd service file..."

sudo bash -c "cat > $SERVICE_FILE" <<EOF
[Unit]
Description=Health Check Monitor
After=network.target

[Service]
Type=oneshot
WorkingDirectory=$APP_DIR
ExecStart=$VENV_DIR/bin/python $APP_DIR/health_check.py --config $APP_DIR/config.yaml
EOF

echo "Creating systemd timer file..."

sudo bash -c "cat > $TIMER_FILE" <<EOF
[Unit]
Description=Run Health Check Every 60 Seconds

[Timer]
OnBootSec=30
OnUnitActiveSec=60
Unit=${SERVICE_NAME}.service

[Install]
WantedBy=timers.target
EOF

echo "Reloading systemd..."
sudo systemctl daemon-reload

echo "Enabling timer..."
sudo systemctl enable ${SERVICE_NAME}.timer
sudo systemctl start ${SERVICE_NAME}.timer

echo "Installation complete."