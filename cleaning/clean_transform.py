import pandas as pd, pathlib, logging
 
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
log = logging.getLogger('cleaner')
 
RAW   = pathlib.Path('/app/data/raw')
CLEAN = pathlib.Path('/app/data/cleaned')
CLEAN.mkdir(parents=True, exist_ok=True)
 
for f in sorted(RAW.glob('*.parquet')):
    log.info(f'Processing {f.name} ...')
    df     = pd.read_parquet(f)
    before = len(df)
 
    # 1. Keep only 2025 records
    df = df[df['tpep_pickup_datetime'].dt.year == 2025]
 
    # 2. Valid distance
    df = df[(df['trip_distance'] > 0) & (df['trip_distance'] <= 500)]
 
    # 3. Valid fares
    df = df[(df['fare_amount'] >= 0) & (df['total_amount'] >= 0)]
 
    # 4. Valid passenger count
    df = df[df['passenger_count'].between(1, 6)]
 
    # 5. No zero/negative duration trips
    df = df[df['tpep_dropoff_datetime'] > df['tpep_pickup_datetime']]
 
    # 6. Fill missing surcharge
    df['congestion_surcharge'] = df['congestion_surcharge'].fillna(0.0)
 
    # 7. Derived columns
    df['trip_duration_minutes'] = (
        (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime'])
        .dt.total_seconds() / 60
    )
    df['month']       = df['tpep_pickup_datetime'].dt.month
    df['hour_of_day'] = df['tpep_pickup_datetime'].dt.hour
    df['day_of_week'] = df['tpep_pickup_datetime'].dt.dayofweek
 
    after = len(df)
    log.info(f'  {before:,} rows -> {after:,} rows (removed {before-after:,})')
 
    out = CLEAN / f.name.replace('yellow_tripdata', 'cleaned_tripdata')
    df.to_parquet(out, index=False)
    log.info(f'  Saved: {out.name}')
