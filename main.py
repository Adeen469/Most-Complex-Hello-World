import hashlib
import os
import random
import sys
import time

from hello_pkg import (TARGET, Blockchain, VirtualMachine,
                       aes_256_gcm_round_trip, chacha20_poly1305_round_trip,
                       cipher_decode, cipher_encode, compile_text, compress,
                       decompress, evolve, generate, generate_c_package,
                       generate_cpp_package, generate_csharp_package,
                       generate_java_package, hash_and_hmac_verify,
                       hybrid_x25519_ml_kem_round_trip,
                       ml_dsa_sign_and_verify, ml_kem_round_trip,
                       run_c_package, run_cpp_package, run_csharp_package,
                       run_java_package, save_and_load, send_and_receive,
                       validate, write_package)


def confirm_and_reveal(final):
    print("warning: the terminal will be cleared, then Hello World will be shown")
    while True:
        try:
            answer = input("ready to see Hello World, y or n: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            print("cancelled, Hello World was not shown")
            return 0
        if answer in ("y", "yes"):
            os.system("cls" if os.name == "nt" else "clear")
            print(final)
            return 0
        if answer in ("n", "no"):
            print("ok, Hello World was not shown")
            return 0
        print("please enter y or n")


def main():
    random.seed()
    start = time.time()
    chain = Blockchain(difficulty=4)

    print("evolving with genetic algorithm")
    evolved, generations = evolve()
    print(f"evolved {evolved!r} in {generations} generations")
    chain.add_block("genetic-algorithm", evolved)

    encoded = cipher_encode(evolved)
    print(f"cipher encoded {encoded!r}")
    chain.add_block("cipher", encoded)

    stored = save_and_load(encoded)
    print("sqlite storage round trip ok")
    chain.add_block("sqlite-storage", stored)

    transported = send_and_receive(stored)
    print("tcp socket transport ok")
    chain.add_block("tcp-socket", transported)

    decoded = cipher_decode(transported)
    if not validate(decoded):
        print("regex validation failed", file=sys.stderr)
        return 1
    print("regex validation ok")
    chain.add_block("regex-validation", decoded)

    aes_ciphertext, aes_plaintext = aes_256_gcm_round_trip(decoded)
    assert aes_plaintext == decoded
    print(f"aes-256-gcm encrypt decrypt ok ciphertext {aes_ciphertext}")
    chain.add_block("aes-256-gcm", aes_ciphertext)

    chacha_ciphertext, chacha_plaintext = chacha20_poly1305_round_trip(decoded)
    assert chacha_plaintext == decoded
    print(f"chacha20-poly1305 encrypt decrypt ok ciphertext {chacha_ciphertext}")
    chain.add_block("chacha20-poly1305", chacha_ciphertext)

    encapsulation, kem_plaintext = ml_kem_round_trip(decoded)
    assert kem_plaintext == decoded
    print(
        "ml-kem-768 post-quantum key exchange encrypt decrypt ok "
        f"encapsulation {encapsulation[:64]}..."
    )
    chain.add_block("ml-kem-768", encapsulation)

    hybrid_ciphertext, hybrid_plaintext = hybrid_x25519_ml_kem_round_trip(decoded)
    assert hybrid_plaintext == decoded
    print(f"x25519-mlkem768 hybrid encrypt decrypt ok ciphertext {hybrid_ciphertext}")
    chain.add_block("x25519-mlkem768-hybrid", hybrid_ciphertext)

    signature, signature_verified = ml_dsa_sign_and_verify(decoded)
    if not signature_verified:
        print("ml-dsa-65 signature verification failed", file=sys.stderr)
        return 1
    print(f"ml-dsa-65 post-quantum signature verified {signature[:64]}...")
    chain.add_block("ml-dsa-65-signature", signature)

    sha256_digest, sha3_digest, hmac_tag, hmac_verified = hash_and_hmac_verify(decoded)
    if not hmac_verified:
        print("hmac verification failed", file=sys.stderr)
        return 1
    print(f"sha-256 {sha256_digest}")
    print(f"sha3-256 {sha3_digest}")
    print(f"hmac-sha256 verified {hmac_tag}")
    chain.add_block("sha256-sha3-hmac", sha256_digest + sha3_digest + hmac_tag)

    vm_code = compile_text(decoded)
    print(f"compiled to {len(vm_code)} vm instructions")
    chain.add_block("vm-compile", vm_code)

    bits, codes = compress(vm_code)
    restored = decompress(bits, codes)
    assert restored == vm_code
    print(f"huffman {len(vm_code)} chars to {len(bits)} bits, round trip ok")
    chain.add_block("huffman", bits)

    output = VirtualMachine().run(restored)
    print("virtual machine output done")
    chain.add_block("virtual-machine", output)

    asm = generate(output)
    with open("hello.asm", "w") as f:
        f.write(asm)
    print("tasm assembly written to hello.asm")
    chain.add_block("tasm-assembly", asm)

    c_files = generate_c_package(output)
    write_package(c_files, "c_stage")
    hex_output = run_c_package(c_files)
    if hex_output is None:
        print("gcc not found, c stage cannot run", file=sys.stderr)
        return 1
    print(f"c package xor hex {hex_output}")
    chain.add_block("c-package", hex_output)

    cpp_files = generate_cpp_package(hex_output)
    write_package(cpp_files, "cpp_stage")
    base64_output = run_cpp_package(cpp_files)
    if base64_output is None:
        print("g++ not found, c++ stage cannot run", file=sys.stderr)
        return 1
    print(f"c++ package base64 {base64_output}")
    chain.add_block("cpp-package", base64_output)

    csharp_files = generate_csharp_package(base64_output)
    write_package(csharp_files, "csharp_stage")
    csharp_base64 = run_csharp_package(csharp_files)
    if csharp_base64 is None:
        print("dotnet not found, c# stage cannot run", file=sys.stderr)
        return 1
    print(f"c# package base64 {csharp_base64}")
    chain.add_block("csharp-package", csharp_base64)

    java_files = generate_java_package(csharp_base64)
    write_package(java_files, "java_stage")
    java_output = run_java_package(java_files)
    if java_output is None:
        print("javac not found, java stage cannot run", file=sys.stderr)
        return 1
    final = java_output
    print("java package done")
    chain.add_block("java-package", final)

    final_signature, final_verified = ml_dsa_sign_and_verify(final)
    if not final_verified:
        print("final ml-dsa-65 signature verification failed", file=sys.stderr)
        return 1
    print("final ml-dsa-65 signature verified")
    chain.add_block("final-signature", final_signature)

    expected = hashlib.sha256(TARGET.encode()).hexdigest()
    actual = hashlib.sha256(final.encode()).hexdigest()
    print("sha256 expected", expected)
    print("sha256 actual  ", actual)
    if actual != expected:
        print("checksum mismatch", file=sys.stderr)
        return 1
    chain.add_block("sha256-verification", actual)

    if not chain.verify():
        print("blockchain verification failed", file=sys.stderr)
        return 1
    print(
        f"blockchain verified {len(chain.blocks)} blocks, "
        "proof of work difficulty 4, every hash starts with 0000"
    )

    print(f"done in {time.time() - start:.2f}s")
    return confirm_and_reveal(final)


if __name__ == "__main__":
    sys.exit(main())
