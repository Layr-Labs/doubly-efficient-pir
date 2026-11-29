#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>

using Word = std::array<uint64_t, 3>;

int main() {
    unsigned id, dimension, rank;
    while (std::cin >> id >> dimension >> rank) {
        if (!dimension || dimension > 192 || !rank || rank > 40)
            return 2;
        std::vector<Word> rows(rank);
        for (unsigned j = 0; j < dimension; ++j) {
            uint64_t column;
            if (!(std::cin >> column) || column >= (uint64_t{1} << rank))
                return 3;
            for (unsigned i = 0; i < rank; ++i)
                if ((column >> i) & 1)
                    rows[i][j / 64] |= uint64_t{1} << (j % 64);
        }
        constexpr unsigned workers_count = 4;
        std::array<std::vector<uint64_t>, workers_count> histograms;
        for (auto& histogram : histograms)
            histogram.resize(dimension + 1);
        std::array<std::thread, workers_count> workers;
        const uint64_t end = uint64_t{1} << rank;
        for (unsigned w = 0; w < workers_count; ++w) {
            workers[w] = std::thread([&, w] {
                const uint64_t start = end*w/workers_count;
                const uint64_t stop = end*(w+1)/workers_count;
                if (start == stop)
                    return;
                Word word{};
                auto add_row = [&](unsigned index) {
                    for (unsigned j = 0; j < word.size(); ++j)
                        word[j] ^= rows[index][j];
                };
                uint64_t gray = start ^ (start >> 1);
                while (gray) {
                    add_row(std::countr_zero(gray));
                    gray &= gray - 1;
                }
                auto record = [&] {
                    const unsigned count = std::popcount(word[0]) +
                        std::popcount(word[1]) + std::popcount(word[2]);
                    ++histograms[w][count];
                };
                if (start)
                    record();
                for (uint64_t i = start + 1; i < stop; ++i) {
                    add_row(std::countr_zero(i));
                    record();
                }
            });
        }
        for (auto& worker : workers)
            worker.join();
        std::cout << id << ' ' << dimension << ' ' << rank;
        for (unsigned j = 0; j <= dimension; ++j) {
            uint64_t count = 0;
            for (const auto& histogram : histograms)
                count += histogram[j];
            std::cout << ' ' << count;
        }
        std::cout << std::endl;
    }
    return std::cin.eof() ? 0 : 4;
}
