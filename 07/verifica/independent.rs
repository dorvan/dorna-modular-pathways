// independent.rs, independent re-derivation of arithmetic.tsv
//
// Written directly from the mathematical definitions, without
// reference to the engine implementation or to the other checkers
// in this deposit. Purpose: break the self-certification loop, // this file recomputes every expected value from scratch.
//
// Definitions (see companion papers 02 and 06):
//   dr9(n), residue of |n| mod 9 labelled 1..9; zero residue -> 9
//   dr9_canon(n), residue of |n| mod 9 labelled 0..8
//   fib_mod9(k), Fibonacci number F_k reduced mod 9 (F_0 = 0, F_1 = 1)
//   pisano24(k), same sequence, deposited as the period-24 witness rows
//
// Build:  rustc --edition=2021 -O independent.rs
// Run:    ./independent arithmetic.tsv

use std::fs;

fn dr9(n: i64) -> i64 {
    let r = n.unsigned_abs() % 9;
    if r == 0 { 9 } else { r as i64 }
}

fn dr9canon(n: i64) -> i64 {
    (n.unsigned_abs() % 9) as i64
}

fn fibm9(k: u64) -> i64 {
    // direct iteration, no period shortcut
    let (mut a, mut b) = (0i64, 1i64);
    for _ in 0..k {
        let t = (a + b) % 9;
        a = b;
        b = t;
    }
    a
}

fn main() {
    let path = std::env::args().nth(1).unwrap_or_else(|| "arithmetic.tsv".into());
    let data = fs::read_to_string(&path).expect("cannot read input");
    let mut total = 0u32;
    let mut bad = 0u32;
    let mut per = [0u32; 4];
    for (lineno, line) in data.lines().enumerate() {
        let v: Vec<&str> = line.split_whitespace().collect();
        if v.is_empty() { continue; }
        assert_eq!(v.len(), 3, "line {}: expected 3 fields", lineno + 1);
        let k: i64 = v[1].parse().expect("bad integer input");
        let want: i64 = v[2].parse().expect("bad integer output");
        let (got, slot) = match v[0] {
            "dr9"        => (dr9(k), 0),
            "dr9_canon"  => (dr9canon(k), 1),
            "fib_mod9"   => (fibm9(k as u64), 2),
            "pisano24"   => (fibm9(k as u64), 3),
            other        => { eprintln!("unknown label '{}' at line {}", other, lineno + 1); std::process::exit(2); }
        };
        per[slot] += 1;
        total += 1;
        if got != want {
            bad += 1;
            eprintln!("MISMATCH line {}: {} {} -> want {}, got {}", lineno + 1, v[0], k, want, got);
        }
    }
    println!("independent re-derivation: {} vectors, {} mismatches (dr9={} dr9_canon={} fib_mod9={} pisano24={})",
             total, bad, per[0], per[1], per[2], per[3]);
    if bad > 0 || total == 0 { std::process::exit(1); }
}
