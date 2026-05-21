#!/bin/bash
set -e

ORDINAL=$(echo "$HOSTNAME" | awk -F'-' '{print $NF}')

# --------------------------
# PRIMARY → do nothing
# --------------------------
if [ "$ORDINAL" -eq "0" ]; then
  echo "Primary node - skipping replication setup"
  exit 0
fi

echo "Replica node starting..."

# --------------------------
# Wait for primary MySQL
# --------------------------
echo "Waiting for primary MySQL..."

until mysql -h mysql-0.mysql-headless -uroot -p"$MYSQL_ROOT_PASSWORD" \
  -e "SELECT 1" >/dev/null 2>&1; do
  sleep 3
done

echo "Primary MySQL reachable"

# --------------------------
# Wait for FULL DB readiness
# --------------------------
echo "Waiting for medicare_db to be fully initialized..."

until mysql -h mysql-0.mysql-headless -uroot -p"$MYSQL_ROOT_PASSWORD" \
  -e "SELECT COUNT(*) FROM medicare_db.patients;" >/dev/null 2>&1; do
  sleep 3
done

echo "Primary DB is ready"

# --------------------------
# Reset local DB (important)
# --------------------------
echo "Resetting local database..."

mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -e "
DROP DATABASE IF EXISTS medicare_db;
CREATE DATABASE medicare_db;
"

# --------------------------
# Copy FULL data snapshot
# --------------------------
echo "Copying database from primary..."

mysqldump \
  -h mysql-0.mysql-headless \
  -uroot \
  -p"$MYSQL_ROOT_PASSWORD" \
  --single-transaction \
  --set-gtid-purged=OFF \
  medicare_db \
| mysql -uroot -p"$MYSQL_ROOT_PASSWORD" medicare_db

echo "Data sync completed"

# --------------------------
# Create users (CRITICAL FIX)
# --------------------------
echo "Creating users on replica..."

mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<EOF

CREATE USER IF NOT EXISTS 'replica'@'%' IDENTIFIED BY 'replica_password';
GRANT REPLICATION SLAVE ON *.* TO 'replica'@'%';

CREATE USER IF NOT EXISTS 'medicare'@'%' IDENTIFIED BY 'medicare123';
GRANT ALL PRIVILEGES ON medicare_db.* TO 'medicare'@'%';

FLUSH PRIVILEGES;

EOF

echo "Users configured"

# --------------------------
# Configure replication
# --------------------------
echo "Configuring GTID replication..."

mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<EOF
CHANGE MASTER TO
  MASTER_HOST='mysql-0.mysql-headless',
  MASTER_USER='replica',
  MASTER_PASSWORD='replica_password',
  MASTER_PORT=3306,
  MASTER_AUTO_POSITION=1;

START SLAVE;
EOF

echo "Replication started"

# --------------------------
# Verify replication
# --------------------------
echo "Checking replication status..."

mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -e "SHOW SLAVE STATUS\G"

echo "Replica setup completed successfully"
