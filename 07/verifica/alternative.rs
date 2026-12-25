// Separate arithmetic cross-check, written for this review. Rust 2021.
use std::{collections::BTreeMap,env,fs};
fn fib(n:u32)->i64 {
    if n==0 {return 0}
    let mut total=0_i64;
    for k in 0..=(n-1)/2 {
        let mut c=1_i64;
        for j in 1..=k {c=c*i64::from(n-k-j)/i64::from(j);}
        total+=c;
    }
    total%9
}
fn main(){
    let mut expected=BTreeMap::new();
    for x in -50_i32..=200 {
        let r=i64::from(x.unsigned_abs()%9);
        expected.insert(("dr9",x),if r==0{9}else{r});
        expected.insert(("dr9_canon",x),r);
    }
    for i in 0..48 {expected.insert(("fib_mod9",i),fib(i as u32));}
    for i in 0..24 {expected.insert(("pisano24",i),fib(i as u32));}
    let f=fs::read_to_string(env::args().nth(1).expect("TSV path")).unwrap();
    for line in f.lines(){
        let v:Vec<_>=line.split('\t').collect();
        assert_eq!(v.len(),3);
        let key=(v[0],v[1].parse::<i32>().unwrap());
        assert_eq!(expected.remove(&key),Some(v[2].parse::<i64>().unwrap()));
    }
    assert!(expected.is_empty());
    println!("574 checked");
}
