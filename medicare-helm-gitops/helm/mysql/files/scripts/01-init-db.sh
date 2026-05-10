#!/bin/bash
set -e

ORDINAL=$(echo "$HOSTNAME" | awk -F'-' '{print $NF}')
echo "Pod ordinal: $ORDINAL"

if [ "$ORDINAL" -eq "0" ]; then
  echo "Initializing database on PRIMARY"

  mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<'EOF'
    SET sql_log_bin = 0;
    CREATE DATABASE IF NOT EXISTS medicare_db;
    USE medicare_db;

    -- Patients table
    CREATE TABLE IF NOT EXISTS patients (
        id INT AUTO_INCREMENT PRIMARY KEY,
        mrn VARCHAR(20) NOT NULL UNIQUE,
        first_name VARCHAR(100) NOT NULL,
        last_name VARCHAR(100) NOT NULL,
        medical_record_number VARCHAR(20),
        date_of_birth DATE,
        status VARCHAR(20) DEFAULT 'active',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    -- Insert patients
    INSERT INTO patients (mrn, first_name, last_name, medical_record_number, date_of_birth, status) VALUES
    ('MRN-001234', 'John', 'Doe', 'MRN-001234', '1985-03-15', 'active'),
    ('MRN-001238', 'Michael', 'Brown', 'MRN-001238', '1982-09-14', 'active'),
    ('MRN-001245', 'Fouad', 'Yasin', 'MRN-001245', '1990-07-10', 'active');

    -- Messages table
    CREATE TABLE IF NOT EXISTS messages (
        id INT AUTO_INCREMENT PRIMARY KEY,
        conversation_id INT NOT NULL,
        patient_id INT NOT NULL,
        sender_id INT NOT NULL,
        receiver_id INT NOT NULL,
        subject VARCHAR(255) DEFAULT 'General',
        body TEXT NOT NULL,
        status VARCHAR(20) DEFAULT 'unread',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (sender_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (receiver_id) REFERENCES patients(id) ON DELETE CASCADE
    );

    -- Insert messages
    INSERT INTO messages (conversation_id, patient_id, sender_id, receiver_id, subject, body, status) VALUES
    (1,1,1,2,'Headache Issue','Hello Dr. Smith, I have been experiencing headaches lately.','read'),
    (1,2,2,1,'Re: Headache Issue','Hello John, how long have you been having these headaches?','read'),
    (1,1,1,2,'Follow-up','For about three days now, mostly in the evening.','read'),
    (1,2,2,1,'Advice','I recommend scheduling a check-up and staying hydrated.','read'),
    (1,1,1,2,'Thanks','Thank you doctor, I will schedule an appointment tomorrow.','unread');

    -- Replication user
    CREATE USER IF NOT EXISTS 'replica'@'%'
      IDENTIFIED WITH mysql_native_password BY 'replica_password';
    GRANT REPLICATION SLAVE ON *.* TO 'replica'@'%';

    -- App user
    CREATE USER IF NOT EXISTS 'medicare'@'%'
      IDENTIFIED WITH mysql_native_password BY 'medicare123';
    GRANT ALL PRIVILEGES ON medicare_db.* TO 'medicare'@'%';

    FLUSH PRIVILEGES;
    SET sql_log_bin = 1;
EOF

else
  echo "Replica pod skipping schema initialization"
fi

