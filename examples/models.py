"""Typed Python dataclass and CSV/Parquet loader for UK Companies House PDF Balance Sheets Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyUkFilingsRecord:
    company_number: Optional[Any] = None
    company_name: Optional[Any] = None
    company_type: Optional[Any] = None
    company_status: Optional[Any] = None
    sic_codes_json: Optional[Any] = None
    sic_sector: Optional[Any] = None
    filing_type: Optional[Any] = None
    accounts_type: Optional[Any] = None
    period_end_date: Optional[Any] = None
    currency: Optional[Any] = None
    turnover_gbp: Optional[Any] = None
    net_assets_gbp: Optional[Any] = None
    fixed_assets_gbp: Optional[Any] = None
    current_assets_gbp: Optional[Any] = None
    cash_at_bank_gbp: Optional[Any] = None
    creditors_due_within_1yr_gbp: Optional[Any] = None
    employees: Optional[Any] = None
    extraction_method: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyUkFilingsRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyUkFilingsRecord(**row) for row in csv.DictReader(f)]
