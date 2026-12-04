from pathlib import Path

import shutil

base=Path.cwd() / 'practice'
base.mkdir(exist_ok=True)

for name in [
    "a.png",
    "b.png",
"c.txt",
"e.docx",
"j.jpg"]:
    (base /name).touch()

groups={
    "图片":{".jpg",".png",".gif"},
    "文档":{".pdf",".txt",".docx"}
}

for p in list(base.iterdir()):
    if not p.is_file():
        continue
    target_dir= base /"其他"
    for group_name,exts in groups.items():
        if p.suffix.lower() in exts:
            target_dir=base /group_name
            break
    target_dir.mkdir(exist_ok=True,parents=True)
    shutil.move(str(p),str(target_dir / p.name))


for i, p in enumerate(sorted((base / "图片").iterdir()), start=1):
    p.rename(p.with_name(f"img_{i:03d}{p.suffix}"))

print('done')