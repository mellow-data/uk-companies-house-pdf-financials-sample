-- Inspect UK Companies House PDF Balance Sheets Sample Dataset sample locally with DuckDB
DESCRIBE SELECT * FROM 'data/sample.parquet';
SELECT * FROM 'data/sample.parquet' LIMIT 15;
