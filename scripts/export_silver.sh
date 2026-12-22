#!/usr/bin/env sh
# silver лежит в каталоге ДЗ6, пути в каталоге контейнерные (/work/warehouse), поэтому читаем образом ДЗ6
set -e
LAKEHOUSE_DIR=${LAKEHOUSE_DIR:-../dz6/warehouse}
docker run --rm \
  -v "$(cd "$LAKEHOUSE_DIR" && pwd):/work/warehouse:ro" \
  -v "$(pwd):/out" \
  -e WAREHOUSE=/work/warehouse -e OUT=/out/data/silver_frontend.parquet \
  dz6-lakehouse:local python /out/scripts/export_silver.py
