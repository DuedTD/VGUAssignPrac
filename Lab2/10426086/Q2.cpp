//chill
#include <bits/stdc++.h>
#define fastios ios_base::sync_with_stdio(false); cin.tie(nullptr);
#define en "\n"
#define bil 1000000000

typedef long long ll;
using namespace std;

int matches_divisor_sum(int n){
    if(n <= 1) return 0;

    int z = 1;
    for(int i = 2; i * i <= n; i++){
        if(n % i == 0){
            z += i;
            if(n / i != i){
                z += n / i;
            }
        }
    }
    //cout << z << " " << n << endl;

    return (z == n ? 1 : 0);
}

int q, n;

int main(){
    fastios;
    //freopen("name.INP", "r", stdin);
    //freopen("name.OUT", "w", stdout);

    cin >> q;

    while(q--){
        cin >> n;
        cout << matches_divisor_sum(n) << endl;
    }
 
    return 0;
}