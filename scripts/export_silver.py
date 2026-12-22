"""Выгрузка silver.frontend_vacancies из каталога ДЗ6 в parquet для ноутбука"""
import os
from pathlib import Path

from pyiceberg.catalog.sql import SqlCatalog

WAREHOUSE = Path(os.environ.get("WAREHOUSE", "/work/warehouse"))
OUT = Path(os.environ.get("OUT", "/out/data/silver_frontend.parquet"))

cat = SqlCatalog("lake", uri=f"sqlite:///{WAREHOUSE / 'catalog.db'}", warehouse=WAREHOUSE.as_uri())
table = cat.load_table("silver.frontend_vacancies")
snap = table.current_snapshot()
arrow = table.scan().to_arrow()
OUT.parent.mkdir(parents=True, exist_ok=True)

import pyarrow.parquet as pq  # noqa: E402

pq.write_table(arrow, OUT)
print(f"silver snapshot {snap.snapshot_id}, rows {arrow.num_rows}, columns {arrow.num_columns} -> {OUT}")
