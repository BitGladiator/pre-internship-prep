from contextlib import contextmanager


@contextmanager
def open_log_file(filename):
    print("Opening log file")

    file = open(filename, "r")

    try:
        yield file
    finally:
        file.close()
        print("Log file closed")


def read_logs(filename):
    with open_log_file(filename) as file:
        for line in file:
            yield line.strip()


def read_errors(filename):
    for line in read_logs(filename):
        if "ERROR" in line:
            yield line


if __name__ == "__main__":
    for error in read_errors("large_log.txt"):
        print(error)
