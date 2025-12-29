-- SQL script to create the labtests table
-- Run this script in your PostgreSQL database before using the Python connection code

CREATE TABLE IF NOT EXISTS labtests (
    id SERIAL PRIMARY KEY,
    test_name VARCHAR(100) NOT NULL,
    test_date DATE NOT NULL,
    patient_id INTEGER,
    result_value DECIMAL(10,2),
    units VARCHAR(20),
    reference_range VARCHAR(50),
    status VARCHAR(20) DEFAULT 'pending',
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create an index on test_date for better query performance
CREATE INDEX IF NOT EXISTS idx_labtests_test_date ON labtests(test_date);

-- Create an index on patient_id for better query performance
CREATE INDEX IF NOT EXISTS idx_labtests_patient_id ON labtests(patient_id);

-- Create an index on status for better query performance
CREATE INDEX IF NOT EXISTS idx_labtests_status ON labtests(status);

-- Insert some sample data for testing
INSERT INTO labtests (test_name, test_date, patient_id, result_value, units, reference_range, status, notes) VALUES
    ('Blood Glucose', '2024-01-15', 1001, 95.5, 'mg/dL', '70-100', 'completed', 'Normal fasting glucose'),
    ('Cholesterol Total', '2024-01-15', 1001, 180.2, 'mg/dL', '<200', 'completed', 'Within normal range'),
    ('Hemoglobin A1C', '2024-01-16', 1002, 6.2, '%', '<7.0', 'completed', 'Good diabetic control'),
    ('Thyroid Stimulating Hormone', '2024-01-17', 1003, 2.1, 'mIU/L', '0.4-4.0', 'completed', 'Normal thyroid function'),
    ('Vitamin D', '2024-01-18', 1004, 25.8, 'ng/mL', '30-100', 'completed', 'Slightly low, recommend supplement'),
    ('Complete Blood Count', '2024-01-19', 1005, NULL, NULL, 'Various', 'pending', 'Awaiting results'),
    ('Lipid Panel', '2024-01-20', 1006, NULL, NULL, 'Various', 'in_progress', 'Sample being processed')
ON CONFLICT DO NOTHING;

-- Display table structure
\d labtests;

-- Show sample data
SELECT * FROM labtests ORDER BY created_at LIMIT 5;
