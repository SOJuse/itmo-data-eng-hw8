# ДЗ8 - ответы decision model из ДЗ7 и экономия вызовов, вариант 8 (Frontend)

Ларкин Григорий, ИИИ-3-ИнжДан-1-5 (на портале 5-15)

Результат - ноутбук `dz8.ipynb`, выводы по каждой части в нём же
Он же в PDF для портала: `report/DZ8_Larkin.pdf`

## Данные
| файл | что это |
|---|---|
| `inputs/answers.csv` | ответы сервиса ДЗ7 (Laya 0.3B в Ollama), 150 вакансий |
| `inputs/batch.jsonl` | эти 150 вакансий: название, описание, поля hh `experience` и `schedule` |
| `data/silver_frontend.parquet` | весь сегмент из silver ДЗ6, 6 707 строк, в репозиторий не кладу, выгружается скриптом |

## Запуск
Нужны Docker с образом ДЗ6 `dz6-lakehouse:local` (каталог Iceberg читается тем же образом, пути в каталоге контейнерные) и uv

```bash
sh scripts/export_silver.sh                       # silver из ../dz6/warehouse -> data/silver_frontend.parquet
LAKEHOUSE_DIR=/путь/к/dz6/warehouse sh scripts/export_silver.sh
uv sync
uv run jupyter nbconvert --to notebook --execute --inplace dz8.ipynb
uv run jupyter nbconvert --to html dz8.ipynb --output report/DZ8_Larkin.html
py report/build.py report/DZ8_Larkin.html         # PDF через Edge, другой путь к Edge - переменная EDGE
```

Журнал выгрузки silver - `logs/01_export_silver.log`

## Решения
| что | как | почему |
|---|---|---|
| инструмент | pandas | данных мало: 150 ответов и 6 707 строк сегмента |
| «реальность» для гипотезы | поле hh `schedule` и поиск слова «удалённо» в тексте | разметки вручную нет, поле hh заполняет работодатель |
| ключ для повторного ответа | название + описание после нормализации | вход модели в ДЗ7 почти тот же, отличие только в регистре и пробелах |
| нормализация | нижний регистр, одинарные пробелы | лишний пробел или перенос строки не должен делать публикацию новой |
