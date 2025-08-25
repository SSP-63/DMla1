#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, opt;
    cout << "Enter number of elements: ";
    cin >> n;

    vector<double> data(n);
    cout << "Enter " << n << " numbers: ";
    for (int i = 0; i < n; i++) {
        cin >> data[i];
    }

    cout << "\nChoose option:\n1. Min-Max Normalization\n2. Z-Score Normalization\nOption: ";
    cin >> opt;

    

    switch (opt) {
        case 1: {
            double new_min, new_max;
            cout << "Enter new min: ";
            cin >> new_min;
            cout << "Enter new max: ";
            cin >> new_max;

            double old_min = *min_element(data.begin(), data.end());
            double old_max = *max_element(data.begin(), data.end());

            cout << "\nOriginal\tNormalized\n";
            for (double x : data) {
                double norm = ((x - old_min) / (old_max - old_min)) * (new_max - new_min) + new_min;
                cout << x << "\t\t" << norm << endl;
            }
            break;
        }

        case 2: {
            double sum = accumulate(data.begin(), data.end(), 0.0);
            double mean = sum / n;

            double sq_sum = 0;
            for (double x : data) sq_sum += pow(x - mean, 2);
            double std_dev = sqrt(sq_sum / n);

            cout << "\nOriginal\tNormalized\n";
            for (double x : data) {
                double norm = (x - mean) / std_dev;
                cout << x << "\t\t" << norm << endl;
            }
            break;
        }

        default:
            cout << "Invalid option!" << endl;
    }
    return 0;
}
