import shutil
import sys


def check(used, limit):
    return "WARNING" if used > limit else "OK"


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    disk = shutil.disk_usage("/")
    used = disk.used / disk.total * 100
    status = check(used, limit)

    print(f"Disk used: {used:.1f}% (limit {limit}%)")
    print(f"STATUS: {status}")
    sys.exit(1 if status == "WARNING" else 0)


if __name__ == "__main__":
    main()