
import csv


def export_assets_to_csv(assets, file_path):
    """
    Экспортирует список оборудования в CSV-файл.
    """

    if not assets:
        raise ValueError("Список оборудования пуст")

    fieldnames = list(assets[0].keys())

    with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(assets)

    return True
