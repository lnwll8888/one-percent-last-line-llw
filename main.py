import os

TEXT = "Tell my charger I loved her, delete my search history, and if I die before the Uber arrives, rate my corpse five stars — I was ready on time, for once."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
