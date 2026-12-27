# Most Complex Hello World

The most over-engineered "Hello World" ever built. Six languages, a blockchain,
post-quantum cryptography, a genetic algorithm and a custom virtual machine —
all to print two words.

## The Chain

Every stage output is mined into a blockchain block (proof-of-work, difficulty 4,
hash must start with `0000`). 22 blocks total, chain verified at the end.

1. **Genetic algorithm** (Python) evolves the string `Hello World` from random characters
2. **Cipher** — reverse + ROT13 encoding
3. **SQLite** storage round-trip
4. **TCP socket** transport with ACK
5. **Regex** validation
6. **AES-256-GCM** encrypt/decrypt (PBKDF2 key derivation)
7. **ChaCha20-Poly1305** encrypt/decrypt
8. **ML-KEM-768** post-quantum key exchange (FIPS 203) + AES-GCM
9. **X25519 + ML-KEM-768 hybrid** key exchange + ChaCha20
10. **ML-DSA-65** post-quantum signature (FIPS 204), sign + verify
11. **SHA-256 + SHA3-256 + HMAC-SHA256** verification
12. Compiled to **custom VM instructions**
13. **Huffman** compression/decompression round-trip
14. Executed on a **custom virtual machine** (30,000-cell tape)
15. **TASM assembly** generated (`hello.asm`, DOS 16-bit)
16. **C package** — XOR-encodes to hex
17. **C++ package** — decodes hex to Base64
18. **C# package** — Base64 decode + ROT13 + re-encode
19. **Java package** — Base64 decode + ROT13 back
20. Final ML-DSA signature + SHA-256 verify + blockchain verify
21. Prints: `Hello World`

No RSA anywhere — post-quantum ML-KEM and ML-DSA are used instead.

## Requirements

All of these are required. There is **no fallback** — if any tool is missing,
the program stops with a clear error at that stage.

| Tool | Version | Check command |
|---|---|---|
| Python | 3.10+ | `python --version` |
| GCC | 11+ | `gcc --version` |
| G++ | 11+ | `g++ --version` |
| .NET SDK | 8 | `dotnet --version` |
| JDK | 17 or 21 | `javac -version` |
| TASM | 5.0 (optional, DOSBox) | `tasm` |

## Run

```bash
pip install -r requirements.txt
python main.py
```

Last line of output:

```
Hello World
```

The TASM assembly can be run separately in DOSBox:

```bash
tasm hello.asm
tlink hello.obj
hello.exe
```

## Structure

```
main.py                  Entry point, runs the full chain
hello.asm                Generated TASM assembly
requirements.txt         cryptography, kyber-py, dilithium-py
hello_pkg/
  evolve.py              Genetic algorithm
  cipher.py              Reverse + ROT13 cipher
  storage.py             SQLite round-trip
  transport.py           TCP socket transport
  validator.py           Regex validation
  encryption.py          AES, ChaCha20, ML-KEM, hybrid, ML-DSA, SHA/HMAC
  blockchain.py          Proof-of-work blockchain
  interpreter.py         Custom virtual machine
  huffman.py             Huffman compression
  tasm.py                TASM assembly generator
  native.py              C / C++ / C# / Java stage runners
c_stage/                 C package (header + source + main)
cpp_stage/               C++ package (header + source + main)
csharp_stage/            C# package (csproj + Transformer + Program)
java_stage/              Java package (com.hello.stage)
```

## Languages

Python, TASM Assembly, C, C++, C#, Java.
