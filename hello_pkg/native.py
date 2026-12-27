import os
import shutil
import subprocess
import tempfile

XOR_KEY = 0x5A


def generate_c_package(text):
    values = ", ".join(str(ord(ch) ^ XOR_KEY) for ch in text)
    header = """#ifndef ENCODER_H
#define ENCODER_H

void print_encoded_hex(void);

#endif
"""
    source = f"""#include <stdio.h>
#include "encoder.h"

static const unsigned char data[] = {{{values}}};

void print_encoded_hex(void) {{
    int length = sizeof(data) / sizeof(data[0]);
    for (int i = 0; i < length; i++) {{
        printf("%02x", data[i]);
    }}
    printf("\\n");
}}
"""
    main = """#include "encoder.h"

int main(void) {
    print_encoded_hex();
    return 0;
}
"""
    return {"encoder.h": header, "encoder.c": source, "main.c": main}


def generate_cpp_package(hex_text):
    header = """#ifndef DECODER_HPP
#define DECODER_HPP

#include <string>

namespace hello {

std::string decode_to_base64(const std::string& hex);

}

#endif
"""
    source = f"""#include "decoder.hpp"

#include <vector>

namespace hello {{

static std::string base64_encode(const std::vector<unsigned char>& data) {{
    static const char table[] =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    std::string out;
    int val = 0;
    int bits = -6;
    for (unsigned char c : data) {{
        val = (val << 8) + c;
        bits += 8;
        while (bits >= 0) {{
            out.push_back(table[(val >> bits) & 0x3F]);
            bits -= 6;
        }}
    }}
    if (bits > -6) {{
        out.push_back(table[((val << 8) >> (bits + 8)) & 0x3F]);
    }}
    while (out.size() % 4) {{
        out.push_back('=');
    }}
    return out;
}}

std::string decode_to_base64(const std::string& hex) {{
    std::vector<unsigned char> bytes;
    for (size_t i = 0; i + 1 < hex.size(); i += 2) {{
        int byte = std::stoi(hex.substr(i, 2), nullptr, 16);
        bytes.push_back(static_cast<unsigned char>(byte ^ {XOR_KEY}));
    }}
    return base64_encode(bytes);
}}

}}
"""
    main = f"""#include <iostream>

#include "decoder.hpp"

int main() {{
    std::cout << hello::decode_to_base64("{hex_text}") << std::endl;
    return 0;
}}
"""
    return {"decoder.hpp": header, "decoder.cpp": source, "main.cpp": main}


def generate_java_package(base64_text):
    decoder = """package com.hello.stage;

import java.util.Base64;

public class Decoder {
    public static String decode(String input) {
        byte[] decoded = Base64.getDecoder().decode(input);
        String text = new String(decoded);
        StringBuilder out = new StringBuilder();
        for (char c : text.toCharArray()) {
            if (c >= 'a' && c <= 'z') {
                out.append((char) ('a' + (c - 'a' + 13) % 26));
            } else if (c >= 'A' && c <= 'Z') {
                out.append((char) ('A' + (c - 'A' + 13) % 26));
            } else {
                out.append(c);
            }
        }
        return out.toString();
    }
}
"""
    main = f"""package com.hello.stage;

public class Main {{
    public static void main(String[] args) {{
        System.out.println(Decoder.decode("{base64_text}"));
    }}
}}
"""
    return {"com/hello/stage/Decoder.java": decoder,
            "com/hello/stage/Main.java": main}


def write_package(files, folder):
    for path, content in files.items():
        full = os.path.join(folder, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as f:
            f.write(content)


def run_c_package(files):
    if shutil.which("gcc") is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        write_package(files, tmp)
        exe = os.path.join(tmp, "program")
        subprocess.run(["gcc", "-O2", "-Wall", "-o", exe,
                        os.path.join(tmp, "main.c"),
                        os.path.join(tmp, "encoder.c")], check=True)
        result = subprocess.run([exe], capture_output=True, text=True,
                                check=True)
        return result.stdout.strip()


def run_cpp_package(files):
    if shutil.which("g++") is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        write_package(files, tmp)
        exe = os.path.join(tmp, "program")
        subprocess.run(["g++", "-O2", "-Wall", "-std=c++17", "-o", exe,
                        os.path.join(tmp, "main.cpp"),
                        os.path.join(tmp, "decoder.cpp")], check=True)
        result = subprocess.run([exe], capture_output=True, text=True,
                                check=True)
        return result.stdout.strip()


def run_java_package(files):
    if shutil.which("javac") is None or shutil.which("java") is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        write_package(files, tmp)
        sources = [os.path.join(tmp, path) for path in files]
        subprocess.run(["javac"] + sources, check=True)
        result = subprocess.run(["java", "-cp", tmp, "com.hello.stage.Main"],
                                capture_output=True, text=True, check=True)
        return result.stdout.strip()


def generate_csharp_package(base64_text):
    project = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>
</Project>
"""
    transformer = """namespace Hello.Stage;

public static class Transformer
{
    public static string Transform(string input)
    {
        byte[] decoded = Convert.FromBase64String(input);
        string text = System.Text.Encoding.UTF8.GetString(decoded);
        char[] chars = text.ToCharArray();
        for (int i = 0; i < chars.Length; i++)
        {
            char c = chars[i];
            if (c >= 'a' && c <= 'z')
            {
                chars[i] = (char)('a' + (c - 'a' + 13) % 26);
            }
            else if (c >= 'A' && c <= 'Z')
            {
                chars[i] = (char)('A' + (c - 'A' + 13) % 26);
            }
        }
        byte[] bytes = System.Text.Encoding.UTF8.GetBytes(new string(chars));
        return Convert.ToBase64String(bytes);
    }
}
"""
    program = f"""using Hello.Stage;

Console.WriteLine(Transformer.Transform("{base64_text}"));
"""
    return {"HelloStage.csproj": project,
            "Transformer.cs": transformer,
            "Program.cs": program}


def run_csharp_package(files):
    if shutil.which("dotnet") is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        write_package(files, tmp)
        result = subprocess.run(
            ["dotnet", "run", "--project", tmp],
            capture_output=True, text=True, check=True)
        return result.stdout.strip()
