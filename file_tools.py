from pathlib import Path
from collections import Counter

folder=Path.home() / "Documents"

files = [p for p in folder.iterdir() if p.is_file()]
print(f"文件夹 {folder} 下共有 {len(files)} 个文件")

counter=Counter([p.suffix for p in files])
for ext, count in counter.most_common():
    print(f"{ext or '无后缀'}: {count} 个")

biggest_files=sorted(files, key=lambda p: p.stat().st_size, reverse=True)[:5]
print("最大的 5 个文件：")
for p in biggest_files:
    size_mb=p.stat().st_size / (1024*1024)
    print(f"{p.name}: {size_mb:.2f} MB")