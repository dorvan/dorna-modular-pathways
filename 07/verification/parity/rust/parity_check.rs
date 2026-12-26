// parity_check.rs, checks the arithmetic.tsv fixture (574 rows)
// for the arithmetic functions of the deterministic NumPath core.
// No external dependencies: `rustc --edition=2021 -O parity_check.rs`
use std::fs;

fn dr9(x: i64) -> i64 {
    // DR9: digital root of |x|; the placeholder is 9 (also for x = 0).
    let mut n = x.abs();
    if n == 0 { return 9; }
    while n > 9 { n = (n / 10) + (n % 10); }
    if n == 0 { 9 } else { n }
}

fn dr9_canon(x: i64) -> i64 {
    // dr9Canon: |x| mod 9 with representative 0..8.
    let r = x.abs() % 9;
    r
}

fn fib_mod9(n: usize) -> i64 {
    // fib(0)=0, fib(1)=1; iteration mod 9.
    if n == 0 { return 0; }
    let (mut a, mut b) = (0i64, 1i64);
    for _ in 1..n { let t = (a + b) % 9; a = b; b = t; }
    b
}

fn pisano24(n: usize) -> i64 {
    // Pisano period mod 9 = 24: the table is fib(i) mod 9, i = 0..23.
    fib_mod9(n)
}

fn main() {
    let path = std::env::args().nth(1).unwrap_or_else(|| "arithmetic.tsv".to_string());
    let data = fs::read_to_string(&path).expect("read arithmetic.tsv");
    let (mut seen, mut bad, mut diff) = (0usize, 0usize, 0usize);
    let mut keys = std::collections::BTreeSet::new();
    for line in data.lines() {
        let f: Vec<&str> = line.split('\t').collect();
        assert_eq!(f.len(),3);
        let label = f[0];
        let inp: i64 = f[1].parse().unwrap();
        let want: i64 = f[2].parse().unwrap();
        let legal = match label {
            "dr9" | "dr9_canon" => (-50..=200).contains(&inp),
            "fib_mod9" => (0..48).contains(&inp),
            "pisano24" => (0..24).contains(&inp),
            _ => false,
        };
        assert!(legal && keys.insert((label,inp)));
        let got = match label {
            "dr9" => dr9(inp),
            "dr9_canon" => dr9_canon(inp),
            "fib_mod9" => fib_mod9(inp as usize),
            "pisano24" => pisano24(inp as usize),
            _ => { bad += 1; continue; }
        };
        seen += 1;
        if got != want { diff += 1; eprintln!("MISMATCH {label} {inp}: got {got} want {want}"); }
    }
    println!("seen={seen} mismatches={diff} unknown_labels={bad}");
    assert_eq!((seen, diff, bad, keys.len()), (574, 0, 0, 574));
    println!("OK 574 vectors | arithmetic fixture parity");
}
