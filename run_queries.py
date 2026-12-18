"""Run the numbered SQL files at the repository root, print the first rows, and save full results to results/*.csv.

  python run_queries.py
"""
import csv, pathlib, sqlite3

ROOT = pathlib.Path(__file__).resolve().parent
queries = sorted(ROOT.glob("[0-9][0-9]_*.sql"))
if not queries:
    raise SystemExit("No numbered SQL query files found.")
db = ROOT / "sales.db"
if not db.is_file():
    raise SystemExit("sales.db is missing. Run python build_db.py first.")
con = sqlite3.connect(db)
results = ROOT / "results"
results.mkdir(exist_ok=True)
for q in queries:
    cur = con.execute(q.read_text(encoding="utf-8"))
    cols = [c[0] for c in cur.description]
    rows = cur.fetchall()
    with (results / f"{q.stem}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows)
    print(f"\n== {q.stem} ({len(rows)} rows) ==")
    print(" | ".join(cols))
    for r in rows[:8]:
        print(" | ".join(str(round(v, 2)) if isinstance(v, float) else str(v) for v in r))
