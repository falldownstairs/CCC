#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int usaco3() {
    int N, Q;
    cin >> N >> Q;

    vector<int> c(N);
    vector<int> t(N);
    for (int i = 0; i < N; ++i) {
        cin >> c[i];
    }
    for (int i = 0; i < N; ++i) {
        cin >> t[i];
    }

    vector<int> diff(N);
    for (int i = 0; i < N; ++i) {
        diff[i] = c[i] - t[i];
    }

    for (int i = 0; i < Q; ++i) {
        int allowed = 0;
        int V, S;
        cin >> V >> S;

        for (int j = 0; j < N; ++j) {
            if (S < diff[j]) {
                allowed++;
            }
        }

        if (allowed >= V) {
            cout << "YES" << endl;
        } else {
            cout << "NO" << endl;
        }
    }

    return 0;
}