-- MediCare+ Database Initialization

CREATE DATABASE IF NOT EXISTS medicare;
USE medicare;

-- --------------------------------------------------
-- Patients table
-- --------------------------------------------------

CREATE TABLE IF NOT EXISTS patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mrn VARCHAR(20) NOT NULL UNIQUE,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    date_of_birth DATE,
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO patients (mrn, first_name, last_name, date_of_birth, status) VALUES
    ('MRN-001234', 'John', 'Doe', '1985-03-15', 'active'),
    ('MRN-001235', 'Jane', 'Smith', '1990-07-22', 'active'),
    ('MRN-001236', 'Robert', 'Johnson', '1978-11-08', 'discharged'),
    ('MRN-001237', 'Emily', 'Williams', '1995-01-30', 'active'),
    ('MRN-001238', 'Michael', 'Brown', '1982-09-14', 'active');

-- --------------------------------------------------
-- Messaging table (conversation-based)
-- --------------------------------------------------

CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    conversation_id INT NOT NULL,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- --------------------------------------------------
-- Dummy conversations for testing
-- --------------------------------------------------

-- Conversation 1: John Doe (patient) ↔ Dr. Jane Smith

INSERT INTO messages (conversation_id, sender_id, receiver_id, message) VALUES
(1, 1, 2, 'Hello Dr. Smith, I have been experiencing headaches lately.'),
(1, 2, 1, 'Hello John, how long have you been having these headaches?'),
(1, 1, 2, 'For about three days now, mostly in the evening.'),
(1, 2, 1, 'I recommend scheduling a check-up and staying hydrated.'),
(1, 1, 2, 'Thank you doctor, I will schedule an appointment tomorrow.');

-- Conversation 2: Emily Williams ↔ Michael Brown

INSERT INTO messages (conversation_id, sender_id, receiver_id, message) VALUES
(2, 4, 5, 'Hi Michael, did you receive your lab results?'),
(2, 5, 4, 'Yes Emily, I received them this morning.'),
(2, 4, 5, 'Great, please upload them so the doctor can review.'),
(2, 5, 4, 'Sure, I will upload them later today.');

-- --------------------------------------------------
-- Grant privileges
-- --------------------------------------------------

GRANT ALL PRIVILEGES ON medicare.* TO 'medicare'@'%';
FLUSH PRIVILEGES;