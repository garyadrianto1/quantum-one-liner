import os

ENTRY = """In one branch I chose the salad; I think about that me often, mostly because he is the only one who finished lunch."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Guard: ensure output directory exists and is writable.
    # Fall back to cwd on OS error.
    try:
        os.makedirs(out_dir, exist_ok=True)
        _probe = os.path.join(out_dir, ".probe")
        _f = open(_probe, "w", encoding="utf-8")
        _f.write("")
        _f.close()
        os.remove(_probe)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
