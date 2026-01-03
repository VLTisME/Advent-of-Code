#include <bits/stdc++.h>

using namespace std;

const int N = 1e9;

signed main(){
    int st = N;
    int res = 0;
    char trn;
    int N, num;
    cin >> N;
    for (int i = 1; i <= N; ++i){
        cin >> trn >> num;
        int pre = st;
        st += (trn == 'L' ? -1 : 1) * num;
        if (st < pre) res += (pre - 1) / 100 - (st - 1) / 100;
        else res += st / 100 - pre / 100;
    }
    cout << res << "\n";
}