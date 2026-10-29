-- Domain 082: City Soundscape Tranquility Acoustic Map
-- Module Category: Environment
-- Self-contained offline telemetry table and historical observations
CREATE TABLE IF NOT EXISTS tbl_city_soundscape_tranquility_acoustic_map (
    record_id VARCHAR(64) PRIMARY KEY,
    node_code VARCHAR(32) NOT NULL,
    ward_id INT NOT NULL,
    latitude NUMERIC(10, 6) NOT NULL,
    longitude NUMERIC(10, 6) NOT NULL,
    metric_primary NUMERIC(12, 4) NOT NULL,
    metric_secondary NUMERIC(12, 4) NOT NULL,
    operational_status VARCHAR(20) DEFAULT 'NORMAL',
    quality_flag INT DEFAULT 1,
    recorded_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Seed records
INSERT INTO tbl_city_soundscape_tranquility_acoustic_map (record_id, node_code, ward_id, latitude, longitude, metric_primary, metric_secondary, operational_status, quality_flag, recorded_at) VALUES 
('REC-082-00001', 'NODE-082-001', 1, 17.385000, 78.486700, 10.17, 5.33, 'NORMAL', 1, CURRENT_TIMESTAMP),
('REC-082-00002', 'NODE-082-002', 2, 17.386000, 78.487700, 10.34, 5.66, 'NORMAL', 1, CURRENT_TIMESTAMP),
('REC-082-00003', 'NODE-082-003', 3, 17.387000, 78.488700, 10.51, 5.99, 'NORMAL', 1, CURRENT_TIMESTAMP);
