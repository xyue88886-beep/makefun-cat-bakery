import shutil
from pathlib import Path

src = Path(__file__).with_name('cat-bakery-redo.png')
for name in ('output.png', 'entry.png', 'result.png'):
    shutil.copyfile(src, Path(__file__).with_name(name))
print('wrote output.png')





