#![forbid(unsafe_code)]
#![deny(clippy::float_arithmetic)]
#[test]
fn exchange_census() {
    for n in 0_u64..=27 {
        let mut fixed=0;
        let mut paired=0;
        let mut total=0;
        for k in 0..=n {
            for i in 0..=n-k {
                for j in 0..=n-k {
                    total+=1;
                    if i==j {fixed+=1;}
                    if i<j {paired+=1;}
                }
            }
        }
        let d=(n+1)*(n+2)*(2*n+3)/6;
        let f=(n+1)*(n+2)/2;
        assert_eq!(total,d);
        assert_eq!(fixed,f);
        assert_eq!(fixed+2*paired,d);
        assert_eq!(fixed+paired,(d+f)/2);
        assert_eq!(paired,(d-f)/2);
        if n==4 {assert_eq!((total,fixed+paired,paired),(55,35,20));}
    }
}
