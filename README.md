# latency-tiles

Calculate nearest-rank p50, p95 and p99 from whitespace-separated nonnegative durations in milliseconds.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
1 2 3 4 100
```

### JSON output

```json
{
  "count": 5,
  "p50": 3,
  "p95": 100,
  "p99": 100
}
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
