import os
ENTRY = "He told his doctor he cooks at home now; I hold three hot sauces, one pickle, and a birthday cake from March."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
