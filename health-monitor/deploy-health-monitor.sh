#!/bin/bash
set -e

SERVICE_NAME="health-check"
APP_DIR="/opt/health-check"
SERVICE_FILE="/etc/systemd/system/${SERVICE_NAME}.service"
TIMER_FILE="/etc/systemd/system/${SERVICE_NAME}.timer"

echo "Creating application directory..."
sudo mkdir -p $APP_DIR

echo "Copying application files..."
sudo cp health_check-alert.py config-alert.yaml $APP_DIR/
sudo chmod +x $APP_DIR/health_check-alert.py

echo "Creating initial state file..."
echo "OK" | sudo tee $APP_DIR/state.txt > /dev/null
sudo chown root:root $APP_DIR/state.txt
sudo chmod 644 $APP_DIR/state.txt


echo "Creating systemd service file..."

sudo bash -c "cat > $SERVICE_FILE" <<EOF
[Unit]
Description=Health Check Monitor

[Service]
Type=oneshot
WorkingDirectory=/opt/health-check
ExecStart=/usr/bin/python3 $APP_DIR/health_check-alert.py --config $APP_DIR/config-alert.yaml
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

echo "Starting timer..."
sudo systemctl start ${SERVICE_NAME}.timer

echo "Current timers:"
systemctl list-timers --all | grep ${SERVICE_NAME}

echo "Installation complete."

