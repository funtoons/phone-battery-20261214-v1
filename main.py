import os

ENTRY = "You used my last 3% as a flashlight to find my charger, which was in your hand."


def main():
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
