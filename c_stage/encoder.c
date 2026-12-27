#include <stdio.h>
#include "encoder.h"

static const unsigned char data[] = {18, 63, 54, 54, 53, 122, 13, 53, 40, 54, 62};

void print_encoded_hex(void) {
    int length = sizeof(data) / sizeof(data[0]);
    for (int i = 0; i < length; i++) {
        printf("%02x", data[i]);
    }
    printf("\n");
}
