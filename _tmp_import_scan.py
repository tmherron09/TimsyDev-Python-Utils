import importlib
import pkgutil
import timsy_utils
mods = [m.name for m in pkgutil.walk_packages(timsy_utils.__path__, timsy_utils.__name__ + '.')]
fails = []
for name in mods:
    try:
        importlib.import_module(name)
    except Exception as e:
        fails.append((name, type(e).__name__, str(e)))
print('TOTAL', len(mods))
print('FAIL', len(fails))
for row in fails[:120]:
    print(f"{row[0]} | {row[1]} | {row[2]}")
