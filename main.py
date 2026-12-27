from pathlib import Path

LINE = "My microwave beeped twice while your typing dots blinked out for good, proving a Hot Pocket has more emotional range."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")
print(LINE)
