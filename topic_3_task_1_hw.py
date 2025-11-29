from pathlib import Path
import shutil
import sys


def scan_directory(path: Path, dest: Path):
    if path.is_file():
        try:
            ext = path.suffix[1:] or "no_ext"
            ext_dir = dest / ext
            ext_dir.mkdir(exist_ok=True)
            shutil.copy2(path, ext_dir)
        except Exception as e:
            print(f"Помилка обробки файлу {path}: {e}")
        return

    try:
        for item in path.iterdir():
            scan_directory(item, dest)
    except Exception as e:
        print(f"Помилка доступу до папки {path}: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Помилка: вкажіть шлях до вихідної директорії.")
        print("Використання: python script.py <source_dir> [destination_dir]")
        sys.exit(1)

    source = Path(sys.argv[1])

    if not source.exists():
        print(f"Помилка: директорія '{source}' не існує.")
        sys.exit(1)

    if not source.is_dir():
        print(f"Помилка: шлях '{source}' не є директорією.")
        sys.exit(1)

    if len(sys.argv) >= 3:
        dest = Path(sys.argv[2])
    else:
        dest = Path("dist")

    try:
        dest.mkdir(exist_ok=True)
    except Exception as e:
        print(f"Помилка створення директорії '{dest}': {e}")
        sys.exit(1)

    scan_directory(source, dest)

    print("Усі файли успішно скопійовані та відсортовані за розширеннями.")
