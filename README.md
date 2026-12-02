<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# UK Companies House PDF Balance Sheets Sample Dataset

Sample of private UK company balance sheets parsed from official Companies House PDF micro-entity and abridged AA filings into flat GBP columns.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**4,991 records**; query `GET https://api.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net](https://mellowdata.net) (`https://api.mellowdata.net/v1/uk-filings` | `https://api.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/uk-companies-house-pdf-financials](https://apify.com/mellowbot/uk-companies-house-pdf-financials) ($12 / 1,000 records)

## Common Use Cases

- Screen private UK limited companies by net assets and cash at bank plus SIC codes
- Automate supplier credit risk checks on private UK filings locked inside scanned PDFs
- Feed structured UK SME financial statements into M&A origination and roll-up models

## Schema (18 columns in sample)

`company_number`, `company_name`, `company_type`, `company_status`, `sic_codes_json`, `sic_sector`, `filing_type`, `accounts_type`, `period_end_date`, `currency`, `turnover_gbp`, `net_assets_gbp`, `fixed_assets_gbp`, `current_assets_gbp`, `cash_at_bank_gbp`, `creditors_due_within_1yr_gbp`, `employees`, `extraction_method`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| company_number | company_name | company_type | company_status | sic_codes_json | sic_sector |
| --- | --- | --- | --- | --- | --- |
| 14111992 | OCS HOLDCO 1 LIMITED | ltd | active | ["64209"] | Financial Services & Holding Companies |
| OC444784 | ADIGIO INVESTMENT LLP | llp | active | [] | General Corporate Services |
| OC444785 | BIDASOA INVESTMENT LLP | llp | active | [] | General Corporate Services |
| OC396986 | WBA UK 1 LLP | llp | active | [] | General Corporate Services |
| OC302417 | AVON CAPITAL ESTATES 1 LLP | llp | active | [] | General Corporate Services |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/uk-companies-house-pdf-financials` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://ut0IR2E2Nfsx5k8Z2.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"minNetAssetsGbp": 100000, "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_uk_companies_house_financials`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_uk_companies_house_financials",
    "arguments": {
  "minNetAssetsGbp": 100000,
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/uk-companies-house-pdf-financials
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/uk-companies-house-pdf-financials.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/uk-companies-house-pdf-financials
- Mellow Data Portal & Direct API Keys: https://mellowdata.net
- Direct Edge REST Endpoint: `https://api.mellowdata.net/v1/uk-filings` (health: `https://api.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://api.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
