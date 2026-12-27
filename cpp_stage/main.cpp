#include <iostream>

#include "decoder.hpp"

int main() {
    std::cout << hello::decode_to_base64("123f3636357a0d3528363e") << std::endl;
    return 0;
}
