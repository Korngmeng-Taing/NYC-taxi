import pandas as pd, pathlib, os, logging
from sqlalchemy import create_engine
from dotenv import load_dotenv
 
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
log = logging.getLogger('loader')
 
load_dotenv('/app/code/docker/.env')
 
DB_URL = (
    f"postgresql://{os.getenv('POSTGRES_USER')}"
    f":{os.getenv('POSTGRES_PASSWORD')}"
    f"@postgres:5432/{os.getenv('POSTGRES_DB')}"
)
engine = create_engine(DB_URL)
log.info('Connected to PostgreSQL')
 
RENAME = {
    'tpep_pickup_datetime':  'pickup_datetime',
    'tpep_dropoff_datetime': 'dropoff_datetime',
    'PULocationID':          'pu_location_id',
    'DOLocationID':          'do_location_id',
    'RatecodeID':            'ratecode_id',
}
KEEP = [
    'pickup_datetime', 'dropoff_datetime', 'passenger_count',
    'trip_distance', 'pu_location_id', 'do_location_id',
    'ratecode_id', 'payment_type', 'fare_amount', 'tip_amount',
    'total_amount', 'congestion_surcharge', 'trip_duration_minutes',
    'month', 'hour_of_day', 'day_of_week'
]
 
CLEAN = pathlib.Path('/app/data/cleaned')
for f in sorted(CLEAN.glob('*.parquet')):
    log.info(f'Loading {f.name} ...')
    df = pd.read_parquet(f).rename(columns=RENAME)[KEEP]
    df.to_sql('taxi_trips', engine, if_exists='append',
              index=False, method='multi', chunksize=5000)
    log.info(f'  {len(df):,} rows inserted')
 
log.info('All 12 months loaded successfully!')
