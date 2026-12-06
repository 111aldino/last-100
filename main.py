import os

ENTRY = "I'd spend it on gas and cheap sandwiches to drive my dad to the lake he talks about, because I keep saying 'next month' and I'm tired of lying to him."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
