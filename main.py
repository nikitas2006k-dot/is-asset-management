"""Точка входа приложения (минимальный пример для ЛПЗ)."""

from src.database import init_db, get_all_assets


def main():
    init_db()
    assets = get_all_assets()
    print(f"Загружено активов: {len(assets)}")
    for a in assets:
        print(f"  {a['id']}: {a['name']} — {a['cost']} руб. ({a['status']})")


if __name__ == "__main__":
    main()
