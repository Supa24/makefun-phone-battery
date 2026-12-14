import os

# The battery's verdict, delivered at its last 3%.
LINE = (
    "At 100% I'm your best friend; at 3% I'm the villain "
    "in your story."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
