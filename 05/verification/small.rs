// Exact unnormalised first and second moments for uniform ordered subsets.
fn choose(m:usize,n:usize)->usize {
    if n>m {return 0;}
    (1..=n).fold(1,|b,j| b*(m-j+1)/j)
}
fn main(){
    let (mut subsets,mut checks)=(0,0);
    for m in 2usize..=12 {
        for n in 2..=m {
            let l=n-1;
            let mut observed=[[[0usize;2];7];8];
            let mut count=0;
            for bits in 0..(1usize<<m) {
                if bits.count_ones() as usize != n {continue;}
                let sites:Vec<usize>=(0..m).filter(|&j|bits&(1usize<<j)!=0).collect();
                count+=1;
                for q in [3usize,5,7] {
                    let mut bins=[0usize;7];
                    for w in sites.windows(2) {bins[(w[1]-w[0])%q]+=1;}
                    for h in 0..q {
                        observed[q][h][0]+=bins[h];
                        observed[q][h][1]+=bins[h]*bins[h];
                    }
                }
            }
            assert_eq!(count,choose(m,n));subsets+=count;
            for q in [3usize,5,7] {
                for h in 0..q {
                    let (mut one,mut two)=(0,0);
                    for k in 1..=m {
                        if k%q!=h {continue;}
                        one+=choose(m-k,n-1);
                        for j in 1..=m-k {
                            if j%q==h {two+=choose(m-k-j,n-2);}
                        }
                    }
                    assert_eq!(observed[q][h],[l*one,l*one+l*(l-1)*two]);
                    checks+=1;
                }
            }
        }
    }
    assert_eq!((subsets,checks),(8100,990));
    println!("OK {subsets} subsets | {checks} moment checks");
}
