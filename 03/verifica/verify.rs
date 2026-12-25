// Rust 2021, standard library only. Input tables have no headers.
fn close(a:f64,b:f64,e:f64){assert!((a-b).abs()<e,"{a} vs {b}");}
fn arithmetic(){
    let mut hist=[0;25];
    for x in 0..9 {for y in 0..9 {
        let (mut a,mut b)=(x,y);
        let mut t=0;
        loop { (a,b)=(b,(a+b)%9); t+=1; assert!(t<=24);
            if (a,b)==(x,y){break;}
        }
        hist[t]+=1;
    }}
    assert_eq!((hist[1],hist[8],hist[24]),(1,8,72));
    let mut seen=std::collections::BTreeSet::new();
    let mut diff=0;
    for line in include_str!("arithmetic.tsv").lines(){
        let v:Vec<_>=line.split_whitespace().collect();
        let k:i32=v[1].parse().unwrap();
        assert!(seen.insert((v[0],k)));
        let r=k.abs()%9;
        let y=match v[0] {
            "dr9"=>if r==0{9}else{r},
            "dr9_canon"=>{if r!=k.rem_euclid(9){diff+=1;} r},
            "fib_mod9"|"pisano24"=>{
                let (mut a,mut b)=(0,1);
                for _ in 0..k {(a,b)=(b,(a+b)%9);}
                a
            },
            _=>panic!()
        };
        assert_eq!(y,v[2].parse::<i32>().unwrap());
    }
    assert_eq!((seen.len(),diff),(574,45));
}
fn choose(n:i128,k:i128)->i128{
    if k>n{return 0;}
    (1..=k).fold(1,|a,j|a*(n-j+1)/j)
}
fn identity(){
    let mut total=0;
    for m in 2i128..=60 {for n in 1..m {
        let mut sum=0;
        for k in 1..=m-n+1 {
            let a=choose(m-k,n-1);
            let b=choose(m-k,n);
            // Divide by C(m,n), use C(m,n+1)/C(m,n)=(m-n)/(n+1).
            assert_eq!(n*((n+1)*b-(m-n)*a),a*(m+1-(n+1)*k));
            sum+=a; total+=1;
        }
        assert_eq!(sum,choose(m,n));
    }}
    assert_eq!(total,37760);
}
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
// Cholesky factorization on the first q-1 coordinates.
fn quadratic(c:&[Vec<f64>],b:&[f64])->f64{
    let n=b.len();
    let mut l=vec![vec![0f64;n];n];
    let mut z=vec![0f64;n];
    for i in 0..n{
        for j in 0..=i{
            let t=c[i][j]-(0..j).map(|k|l[i][k]*l[j][k]).sum::<f64>();
            let value=if i==j {assert!(t>0.);t.sqrt()} else {t/l[j][j]};
            l[i][j]=value;
        }
        let y=b[i]-(0..i).map(|k|l[i][k]*z[k]).sum::<f64>();
        z[i]=y/l[i][i];
    }
    z.iter().map(|x|x*x).sum()
}
fn windows(){
    let mut chi=[0f64;6];
    let mut it=include_str!("chunks.tsv").lines();
    let mut total=0;
    for line in include_str!("windows.tsv").lines(){
        let v=numbers(line);let q=v[1] as usize;let m=v[2] as usize;
        assert_eq!(v[0],total as f64);total+=1;
        let rows:Vec<_>=(0..m).map(|_|numbers(it.next().unwrap())).collect();
        let ns:Vec<f64>=rows.iter().map(|a|{
            assert_eq!(&a[..2],&v[..2]);assert_eq!(a.len(),2+2*q);
            a[2..2+q].iter().sum::<f64>()
        }).collect();
        let s:f64=ns.iter().sum();
        close(s*s/ns.iter().map(|x|x*x).sum::<f64>(),v[3],1e-10);
        for mode in 0..2{
            let mut means=vec![0.;q];let mut d=vec![vec![0.;m];q];
            for j in 0..q{
                let mut avg=0.;
                for i in 0..m{
                    d[j][i]=rows[i][2+j]/ns[i]-mode as f64*rows[i][2+q+j];
                    avg+=ns[i]*d[j][i]/s;
                }
                means[j]=avg;for x in &mut d[j]{*x-=avg;}
            }
            let cov=|a:usize,b:usize| (0..m).map(|i|ns[i]*d[a][i]*d[b][i]).sum::<f64>();
            let mut best=0f64;
            for a in 0..q{for b in 0..a{
                let r=cov(a,b)/(cov(a,a)*cov(b,b)).sqrt();
                assert!(r.is_finite());best=best.max(r.abs());
            }}
            close(best,v[4+mode],1e-10);
            if mode==1 {
                let mut c=vec![vec![0.;q-1];q-1];
                for a in 0..q-1 {for b in 0..q-1{
                    c[a][b]=cov(a,b)/(s*(m-1) as f64);
                }}
                chi[q]+=quadratic(&c,&means[..q-1]);
            }
        }
    }
    close(chi[3],7.367422514351139,1e-7);
    close(chi[5],34.560396451730576,1e-7);
    assert_eq!(total,17);assert!(it.next().is_none());
}
fn main(){arithmetic();identity();gaps();windows();
    println!("OK 574 vectors | 81 states | 37760 identities | 15 bins | 17 windows");}
