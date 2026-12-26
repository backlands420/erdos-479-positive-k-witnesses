# Erdős #479: 107 positive k with a first explicit witness n > 8·10^10

Erdős problem #479 (Graham's question) asks whether, for every integer k ≠ 1, there are infinitely many n with 2^n ≡ k (mod n). This repository does **not** address that question. It is finite data only.

## What is here

`witnesses_new.tsv` has 107 rows (k, n, p, q) with 2 ≤ k ≤ 20000 and, for each:

- n > 8·10^10 and n > k,
- 2^n ≡ k (mod n),
- n = p·q, where q is a prime dividing 2^p − k (p is a small integer, not always prime).

Why these are new, as far as we could find:

- **28 of them have k ≤ 10000** and are marked unknown (−1, so least n > 10^13) in Nick Hobson's table for OEIS A036236 (k = 1..10000, version of 29 Jan 2024, 93 unknown entries). Our witnesses for these k are all above 10^13, consistent with that table.
- **79 of them have 10000 < k ≤ 20000**, beyond the OEIS table, and have no strict solution n ≤ 8·10^10 in N. F. Martini's table (`data/e479_least_n_8e10.tsv.gz` in github.com/rolottr/erdos-479-graham-residues, reviewed as submission bqp3gp).

All 107 k are among the 456 values k ∈ [0, 20000] with no solution n ≤ 8·10^10 in Martini's table (k = 1 has none at all). TheAlex9817's submission xvyy9y covers only negative k.

`witnesses_already_in_oeis.tsv` lists 59 further k ≤ 10000 for which we also found a witness, but which **already have a known solution** in the OEIS table (the last column is the OEIS least n; ours is never smaller). They are included only for completeness and are not claimed as new.

The new witnesses range from n = 194,854,497,401 (k = 12849) to a 77-digit n (k = 17545). The least solution n is not claimed for any k.

## How they were found

For small p, factor 2^p − k and try n = p·q for each prime factor q > k. The search only finds candidates; the claim rests on the witnesses, which anyone can check.

## How to check

    python verify.py witnesses_new.tsv witnesses_already_in_oeis.tsv

Standard library only. It checks every condition above for every row, plus a control (the same n fails for k + 1) and, for the second file, that our n is not below the OEIS least n. Output: 107 rows / 107 distinct k / 0 failures, and 59 rows / 59 distinct k / 0 failures.

## Who did what

Claude (Anthropic, via Claude Code) ran the search and wrote this repository. A second Claude session rechecked all 166 rows with its own script (including primality of every q), cross-checked the k against Martini's table and the OEIS A036236 table, and split off the 59 already known. No human check of the mathematics.
