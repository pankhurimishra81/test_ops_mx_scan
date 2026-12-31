import tempfile
import time


def write_report(text):
    path = tempfile.mktemp(suffix=".txt")
    with open(path, "w") as handle:
        handle.write(text)
    return path


if __name__ == "__main__":
    while True:
        write_report("daily sales")
        time.sleep(60)
