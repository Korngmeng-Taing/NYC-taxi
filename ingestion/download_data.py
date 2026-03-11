import requests, pathlib, logging
 
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
log = logging.getLogger('downloader')
 
BASE_URL = 'https://d37ci6vzurychx.cloudfront.net/trip-data'
RAW_DIR  = pathlib.Path('/app/data/raw')
RAW_DIR.mkdir(parents=True, exist_ok=True)
 
for month in range(1, 13):
    mm    = f'{month:02d}'
    fname = f'yellow_tripdata_2025-{mm}.parquet'
    url   = f'{BASE_URL}/{fname}'
    dest  = RAW_DIR / fname
 
    if dest.exists():
        log.info(f'[SKIP] {fname} already downloaded')
        continue
 
    log.info(f'[DOWNLOAD] {url}')
    r = requests.get(url, stream=True, timeout=180)
    r.raise_for_status()
    with open(dest, 'wb') as f:
        for chunk in r.iter_content(chunk_size=1024 * 1024):
            f.write(chunk)
    size_mb = dest.stat().st_size / 1_000_000
    log.info(f'[OK] {fname} saved ({size_mb:.1f} MB)')
 
log.info('All 12 files downloaded.')
