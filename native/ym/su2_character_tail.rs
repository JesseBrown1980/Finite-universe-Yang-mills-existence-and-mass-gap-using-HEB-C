//! Fixed-lattice SU(2) single-plaquette character tail certificate.
#![forbid(unsafe_code)]
type Ball = (i128,i128);
const S: i128 = 1_i128 << 48;
const N: i128 = 12;
const D: i128 = 1_000_000;
const MU: i128 = (N+1)*(N+3);

fn floor(n:i128,d:i128)->i128 {
    assert_ne!(d,0);
    if d>0 {n.div_euclid(d)} else {(-n).div_euclid(-d)}
}
fn ceil(n:i128,d:i128)->i128 { -floor(-n,d) }
fn exact(n:i128)->Ball {(n*S,n*S)}
fn sub(a:Ball,b:Ball)->Ball {(a.0-b.1,a.1-b.0)}
fn reciprocal(a:Ball)->Ball {
    assert!(a.0<=a.1 && (a.0>0 || a.1<0));
    (floor(S*S,a.1),ceil(S*S,a.0))
}
fn inertia(e:i128,tail:bool)->usize {
    let en=(floor(e*S,D),ceil(e*S,D));
    assert!(en.1<MU*S);
    let mut prev=None;
    let mut negative=0;
    for n in 0..=N {
        let mut p=sub(exact(n*(n+2)+2),en);
        if n==N && tail {
            p=sub(p,reciprocal(sub(exact(MU),en)));
        }
        if let Some(q)=prev { p=sub(p,reciprocal(q)); }
        assert!(p.0<=p.1 && (p.0>0 || p.1<0),"unresolved pivot");
        negative+=usize::from(p.1<0);
        prev=Some(p);
    }
    negative
}
fn verify() {
    let brackets=[(1_686_720,1_686_721),(5_113_008,5_113_009),
                  (10_057_352,10_057_353)];
    for (k,(lo,hi)) in brackets.into_iter().enumerate() {
        assert_eq!(hi-lo,1);
        assert_eq!(inertia(lo,true),k);
        assert_eq!(inertia(hi,false),k+1);
        // Swapping endpoints must not certify the same bracket.
        assert_eq!(inertia(hi,true),k+1);
        assert_eq!(inertia(lo,false),k);
        println!("SU2_TAIL_EIGEN|index={}|lower={lo}/{D}|upper={hi}/{D}|PASS",k+1);
    }
    assert_eq!(brackets[1].0-brackets[0].1,3_426_287);
    assert_eq!(brackets[1].1-brackets[0].0,3_426_289);
    println!("SU2_TAIL|cutoff_twice_spin=12|basis=13|tail_floor=195|coupling_norm=1|gap_lower=3426287/1000000|gap_upper=3426289/1000000|scope=SINGLE_PLAQUET|PASS");
}
fn main(){verify();}
#[cfg(test)]
mod tests {
    #[test]
    fn exact_brackets(){super::verify();}
}
