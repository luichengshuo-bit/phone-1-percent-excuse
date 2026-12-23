"""Phone at 1%: The Funniest Excuse - makes you talk to the barista."""

import os

ENTRY_TEXT = "I died at 1% so you have to talk to the barista."

def main():
    output_dir = "/output"
    target_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except (PermissionError, OSError):
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
