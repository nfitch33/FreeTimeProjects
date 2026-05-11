// replace_with_4.cc

#include <iostream>
#include <fstream>
#include <vector>
#include <sstream>
#include <cctype>

int main() {
    std::ifstream infile("cardlist.txt");
    if (!infile) {
        std::cerr << "Error: Could not open input.txt\n";
        return 1;
    }

    // Read entire file into a string
    std::stringstream buffer;
    buffer << infile.rdbuf();
    std::string content = buffer.str();

    std::vector<int> numbers;
    std::stringstream ss(content);
    char ch;

    // Extract all integers from the file
    while (ss >> ch) {
        if (std::isdigit(ch) || ch == '-') {
            ss.putback(ch);
            int num;
            ss >> num;
            numbers.push_back(num);
        }
    }

    // Replace all values with 4
    for (auto &v : numbers) {
        v = 4;
    }

    // Write output
    std::ofstream outfile("output.txt");
    if (!outfile) {
        std::cerr << "Error: Could not create output.txt\n";
        return 1;
    }

    outfile << "m_CardCollectedList:[";
    for (size_t i = 0; i < numbers.size(); ++i) {
        outfile << numbers[i];
        if (i != numbers.size() - 1) {
            outfile << ",";
        }
    }
    outfile << "]";

    std::cout << "Done. Output written to output.txt\n";
    return 0;
}