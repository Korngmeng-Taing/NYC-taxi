CREATE TABLE IF NOT EXISTS taxi_trips (
    id                     BIGSERIAL PRIMARY KEY,
    pickup_datetime        TIMESTAMP NOT NULL,
    dropoff_datetime       TIMESTAMP NOT NULL,
    passenger_count        SMALLINT,
    trip_distance          NUMERIC(8,2),
    pu_location_id         SMALLINT,
    do_location_id         SMALLINT,
    ratecode_id            SMALLINT,
    payment_type           SMALLINT,
    fare_amount            NUMERIC(10,2),
    tip_amount             NUMERIC(10,2),
    total_amount           NUMERIC(10,2),
    congestion_surcharge   NUMERIC(6,2) DEFAULT 0,
    trip_duration_minutes  NUMERIC(8,2),
    month                  SMALLINT,
    hour_of_day            SMALLINT,	
    day_of_week            SMALLINT
);
 
-- Indexes for fast dashboard queries
CREATE INDEX IF NOT EXISTS idx_pickup  ON taxi_trips (pickup_datetime);
CREATE INDEX IF NOT EXISTS idx_month   ON taxi_trips (month);
CREATE INDEX IF NOT EXISTS idx_hour    ON taxi_trips (hour_of_day);
CREATE INDEX IF NOT EXISTS idx_pu_loc  ON taxi_trips (pu_location_id);
