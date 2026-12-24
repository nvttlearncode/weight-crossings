"""Exact winner intervals between two scoring policies."""
import argparse
import csv
from fractions import Fraction


def read_scores(stream):
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    if (len(header) < 3 or header[0] != "option" or len(set(header)) != len(header)
            or any(not field.strip() for field in header)):
        raise ValueError("Expected option and at least two distinct criteria")
    data = {}
    for line, row in enumerate(rows, 2):
        if len(row) != len(header) or not row[0].strip() or row[0] in data:
            raise ValueError(f"Row {line}: invalid width or missing/duplicate name")
        data[row[0]] = [Fraction(value) for value in row[1:]]

    profiles = []
    for key in ("start", "end"):
        weights = data.pop(key, [])
        total = sum(weights)
        if total <= 0 or min(weights) < 0:
            raise ValueError(f"Need nonnegative {key} weights with positive sum")
        profiles.append([weight / total for weight in weights])
    if not data:
        raise ValueError("No options")
    return {
        name: tuple(sum(w * x for w, x in zip(profile, scores)) for profile in profiles)
        for name, scores in data.items()
    }


def winners(scores):
    """Intersect the half-intervals on which each option beats or ties a rival."""
    intervals = []
    for name, (start, end) in scores.items():
        low, high = Fraction(0), Fraction(1)
        for left, right in scores.values():
            gap = start - left
            slope = end - right - gap
            if slope > 0:
                low = max(low, -gap / slope)
            elif slope < 0:
                high = min(high, -gap / slope)
            elif gap < 0:
                break
            if low > high:
                break
        else:
            intervals.append((low, high, name))
    return sorted(intervals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    try:
        with open(args.csv, encoding="utf-8-sig", newline="") as stream:
            scores = read_scores(stream)
    except (OSError, csv.Error, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    for low, high, name in winners(scores):
        print(f"[{low}, {high}] {name}")


if __name__ == "__main__":
    main()
