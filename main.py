import shutil
from pathlib import Path

src = Path(__file__).with_name('media-generation-cat-secretly-running-christmas-0-97ac8339-fbdd-433f-9f08-1a5c4a7d2883.png')
for name in ('output.png', 'entry.png', 'result.png'):
    shutil.copyfile(src, Path(__file__).with_name(name))
print('wrote output.png')
