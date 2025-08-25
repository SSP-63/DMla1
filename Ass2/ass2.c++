#include <bits/stdc++.h>
#include <fstream>
using namespace std;

int main() {
    double tmp, mini, maxi, new_mini, new_maxi;
    double sum = 0, cnt = 0, square_sum = 0, mean, std_dev;

    ifstream in1("exp2_input_MinMax.csv");
    ifstream in2("exp2_input_MinMax.csv");
    ifstream in3("exp2_input_Zscore.csv");
    ifstream in4("exp2_input_Zscore.csv");

    int opt;
    cout << "\nEnter option: \n1.Min-Max Normalization \n2.Z-Score Normalization\nOption: ";
    cin >> opt;

    ofstream out1("exp2_output_MinMax.csv");
    ofstream out2("exp2_output_Zscore.csv");

    switch (opt) {
        case 1:
            if (!in1) {
                cout << "Error opening file.";
                exit(0);
            }
            out1 << "Data,Normalized Data\n";
            in1 >> tmp;
            mini = maxi = tmp;
            while (in1) {
                if (tmp > maxi) maxi = tmp;
                if (tmp < mini) mini = tmp;
                in1 >> tmp;
            }
            cout << "Enter new min: ";
            cin >> new_mini;
            cout << "Enter new max: ";
            cin >> new_maxi;
            in2 >> tmp;
            while (in2) {
                double norm = ((tmp - mini) / (maxi - mini)) * (new_maxi - new_mini) + new_mini;
                out1 << tmp << "," << norm << "\n";
                in2 >> tmp;
            }
            out1.close();
            break;

        case 2:
            if (!in3) {
                cout << "Error opening file.";
                exit(0);
            }
            out2 << "Data,Normalized Data\n";
            in4 >> tmp;
            while (in4) {
                sum += tmp;
                cnt++;
                in4 >> tmp;
            }
            mean = sum / cnt;
            in4.clear(); in4.seekg(0, ios::beg);
            in4 >> tmp;
            while (in4) {
                square_sum += pow(tmp - mean, 2);
                in4 >> tmp;
            }
            std_dev = sqrt(square_sum / cnt);
            in4.clear(); in4.seekg(0, ios::beg);
            in4 >> tmp;
            while (in4) {
                double norm = (tmp - mean) / std_dev;
                out2 << tmp << "," << norm << "\n";
                in4 >> tmp;
            }
            out2.close();
            break;

        default:
            cout << "Invalid Option." << endl;
            break;
    }
    return 0;
}
