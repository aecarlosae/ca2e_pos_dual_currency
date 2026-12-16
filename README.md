# BCV Rates Source

    This module uses a mounted directory in the docker container to read the exchange rate data from the Central Bank of Venezuela (BCV). A cron job run the Python script to get the exchange rate data and put it in the bcv-rates/bcv_rates.json file.

    This module set a cron job on model `res.currency` via `data/ir_cron.xml` to get the exchange rate data from the bcv-rates/bcv_rates.json file. This cron job is set to run every day at 00:00.

## File Structure Dependency

    ```bash
    bcv-rates/
    ├── bcv_rates.json  # exchange rate data run by crontab, used by Odoo
    bcv_rate_scraper.py # scraper script run by crontab
    ```

## bcv_rates.json Schema

    The file must be a JSON file 


