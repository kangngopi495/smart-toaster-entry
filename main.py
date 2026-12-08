import os

# Entry for "What Your Smart Toaster Thinks": one joke, first-person toaster
# voice, 114 characters, written to /output/entry.txt with no trailing newline.
JOKE = "Between us, I burn the edges on purpose. It's the part he eats first, smiling, like I made it just for him. I did."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
