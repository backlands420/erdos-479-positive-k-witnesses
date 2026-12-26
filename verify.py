"""Check the witnesses for Erdos problem #479 (positive k).

For each row (k, n, p, q, ...) it checks: n > 8*10^10, n > k, 2^n = k (mod n),
n = p*q, q divides 2^p - k, and a control (k+1 fails).
Standard library only. Usage: python verify.py witnesses_new.tsv [witnesses_already_in_oeis.tsv]
"""
import sys

def check(path):
    lines = open(path).read().strip().split("\n")[1:]
    bad = 0
    ks = set()
    for line in lines:
        f = line.split("\t")
        k, n, p, q = (int(x) for x in f[:4])
        ks.add(k)
        ok = (k > 1 and n > 8 * 10**10 and n > k and pow(2, n, n) == k % n
              and p * q == n and (pow(2, p, q) - k) % q == 0
              and pow(2, n, n) != (k + 1) % n)
        if len(f) > 4:  # known least n from OEIS A036236: ours must not be smaller
            ok = ok and n >= int(f[4])
        if not ok:
            bad += 1
            print("FAIL", path, k)
    print(path, ":", len(lines), "rows,", len(ks), "distinct k,", bad, "failures")
    return bad

if __name__ == "__main__":
    paths = sys.argv[1:] or ["witnesses_new.tsv", "witnesses_already_in_oeis.tsv"]
    sys.exit(1 if sum(check(p) for p in paths) else 0)
