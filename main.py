"""Calculate nearest-rank p50, p95 and p99 from whitespace-separated nonnegative durations in milliseconds."""
import argparse
import json
import sys


def transform(text):
    import math
    values = sorted(map(float, text.split()))
    if not values or any(x < 0 or not math.isfinite(x) for x in values):
        raise ValueError("Expected finite nonnegative durations")
    return {"count":len(values), **{f"p{p}":values[math.ceil(p*len(values)/100)-1]
                                  for p in (50,95,99)}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
