import os

SENTENCE = (
    "While you were on holiday, June watered your plastic fern for fourteen "
    "days with my key, so I died watching it drip — congratulations, the "
    "fake one is thriving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
