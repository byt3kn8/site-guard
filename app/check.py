"""Check one website: is it up, and how fast does it answer?"""

import sys
import time
import urllib.error
import urllib.request


def check(url):
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            status = response.status
    except urllib.error.HTTPError as error:
        status = error.code
    except OSError as error:
        return f"DOWN {url} ({error})", False

    ms = round((time.perf_counter() - start) * 1000)
    if status >= 400:
        return f"DOWN {url} status={status} time={ms}ms", False
    return f"UP {url} status={status} time={ms}ms", True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py https://example.com")
    message, is_up = check(sys.argv[1])
    print(message)
    sys.exit(0 if is_up else 1)
