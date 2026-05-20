import os
import shutil
import sys
def copy_and_sort_files(src_dir, dest_dir):
    try:
        if not os.path.exists(dest_dir):
            os.mkdir(dest_dir)
    except PermissionError:
        print(f"Немає доступу до створення папки: {dest_dir}")
        return
    def recursive_copy(current_path):
        try:
            for item in os.listdir(current_path):
                item_path = os.path.join(current_path, item)
                if os.path.isdir(item_path):
                    recursive_copy(item_path)  # рекурсія для піддиректорій
                elif os.path.isfile(item_path):
                    ext = os.path.splitext(item)[1].lower().strip('.')
                    if not ext:
                        ext = 'no_extension'
                    target_dir = os.path.join(dest_dir, ext)
                    if not os.path.exists(target_dir):
                        os.mkdir(target_dir)
                    target_path = os.path.join(target_dir, item)
                    try:
                        shutil.copy2(item_path, target_path)
                        print(f"Скопійовано: {item_path} -> {target_path}")
                    except PermissionError:
                        print(f"Немає доступу до копіювання файлу: {item_path}")
        except PermissionError:
            print(f"Немає доступу до директорії: {current_path}")
    recursive_copy(src_dir)
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів за розширенням.")
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument("destination", nargs='?', default="dist", help="Шлях до директорії призначення (за замовчуванням dist)")
    args = parser.parse_args()
    copy_and_sort_files(args.source, args.destination)