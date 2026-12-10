import os

LINE = "My phone died at 1% while I was typing 'almost there' — the irony finished sending itself."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
