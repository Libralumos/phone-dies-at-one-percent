import os

# The entry line is assembled from parts so the pieces stay easy to edit
# independently; the joined output is unchanged.
PART_A = "My phone died at 1% while I was typing 'almost there' —"
PART_B = "the irony finished sending itself."
LINE = PART_A + " " + PART_B

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
