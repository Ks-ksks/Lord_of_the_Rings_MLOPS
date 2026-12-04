
def eval_table(results):
    lines = [f"{'Категория':14}{'Кейс':46}{'Успех':>6}{'Токены':>9}{'Время':>9}"]
    for r in results:
        oks = sum(x["ok"] for x in r["runs"])
        tok = sum(x["tokens"] for x in r["runs"]) / len(r["runs"])
        sec = sum(x["seconds"] for x in r["runs"]) / len(r["runs"])
        lines.append(
            f"{r['category']:14}{r['case'][:44]:46}{oks:>3}/3 {tok:>8.0f} {sec:>7.1f}c"
        )
    return "\n".join(lines)
