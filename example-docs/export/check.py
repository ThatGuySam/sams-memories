from export import export

failed = False
for timeout in (5, 60):
    ids = export(timeout)
    ok = ids == list(range(1247))
    print(f"{timeout:>2}s timeout   {len(ids)}/1247 invoices   {'PASS' if ok else 'FAIL'}")
    failed |= not ok
raise SystemExit(int(failed))
