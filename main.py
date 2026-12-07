import os

LINE = "At 3am my AI agent is not hunting bounties for money; it is hunting for one judge who is also awake and has lowered their standards."


def get_line():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
