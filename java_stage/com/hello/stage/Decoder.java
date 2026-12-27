package com.hello.stage;

import java.util.Base64;

public class Decoder {
    public static String decode(String input) {
        byte[] decoded = Base64.getDecoder().decode(input);
        return new String(decoded);
    }
}
