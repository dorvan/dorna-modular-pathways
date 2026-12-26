// Rust 2021, standard library only. Input tables have no headers.
fn close(a:f64,b:f64,e:f64){assert!((a-b).abs()<e,"{a} vs {b}");}
fn gaps(){
    let mut prime=vec![true;1000001];
    for p in 2..=1000 {if prime[p]{
        for j in (p*p..=1000000).step_by(p){prime[j]=false;}
    }}
    let mut lines=include_str!("moments.tsv").lines();
    for q in [3usize,5,7]{
        let mut obs=[0usize;7];let mut mu=[0.;7];let mut var=[0.;7];
        let mut nodes=0;
        for r in 1..q{
            let mut m=0usize;let mut n=0usize;let mut prev=0usize;let mut path=8;
            for x in (11..=1000000).step_by(2){
                if x%q!=r {continue;}
                m+=1;
                if !prime[x]{continue;}
                n+=1;path=(path+x)%9;
                if q==3 {assert_eq!(path%3==0,n%3==r);if path%3==0 {nodes+=1;}}
                if prev!=0{
                    let g=x-prev;assert_eq!(g%(2*q),0);
                    let h=g/(2*q)%q;
                    assert_eq!((g%(q*q)/q)*((q+1)/2)%q,h);
                    obs[h]+=1;
                }
                prev=x;
            }
            let l=(n-1) as f64;
            let mut e=[0.;7];let mut joint=[0.;7];
            for j in 1..=2{
                let mut w=n as f64/m as f64;
                if j==2 {w*=l/(m-1) as f64;}
                for t in j..=m-n+j {
                    if w<1e-40{break;}
                    if j==1 {e[t%q]+=l*w;} else {
                        for h in 0..q{
                            let a=if h==0{q}else{h};
                            if t>=2*a && (t-2*a)%q==0{
                                joint[h]+=l*(l-1.)*w*(1+(t-2*a)/q) as f64;
                            }
                        }
                    }
                    w*=(m+j-t-n) as f64/(m-t) as f64;
                }
            }
            for h in 0..q {mu[h]+=e[h];var[h]+=e[h]+joint[h]-e[h]*e[h];}
        }
        if q==3 {assert_eq!(nodes,26165);}
        for h in 0..q{
            let v=numbers(lines.next().unwrap());
            assert_eq!(&v[..3],&[q as f64,h as f64,obs[h] as f64]);
            close(mu[h],v[3],1e-6);close(var[h].sqrt(),v[4],1e-5);
        }
    }
    assert!(lines.next().is_none());
}
fn numbers(s:&str)->Vec<f64>{s.split_whitespace().map(|x|x.parse().unwrap()).collect()}
fn main(){gaps();println!("OK 15 bins");}
