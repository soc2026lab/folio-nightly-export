# Folio Nightly Export

Hotel operations IT job that exports the previous day's guest folios to the
finance data warehouse. It runs every night at 02:30 (Asia/Macau) from the batch
scheduler, after the night audit has closed the business day.

The job reads from `folio-rpt.sandschina.com`, the read-only MSSQL replica of the
folio database (port 1433), and loads the files into the warehouse ingest host
`fdw-ingest.sandschina.com`. All connection settings and the schedule are in
`config/production.yaml`; the job uses the `svc_folio_export` service account.

To deploy a new version, install the packages in `requirements.txt` on the batch
host and replace `export.py`. If the finance team reports a missing day, re-run
the job with the date as the first argument.
Last reviewed: 2026-12-18
