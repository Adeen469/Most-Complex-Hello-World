def compile_text(text):
    code = []
    current = 0
    for ch in text:
        diff = ord(ch) - current
        if diff > 0:
            code.append("+" * diff)
        elif diff < 0:
            code.append("-" * (-diff))
        code.append(".")
        current = ord(ch)
    return "".join(code)


class VirtualMachine:
    def __init__(self, tape_size=30000):
        self.tape = [0] * tape_size
        self.pointer = 0
        self.output = []

    def run(self, code):
        jumps = {}
        stack = []
        for i, cmd in enumerate(code):
            if cmd == "[":
                stack.append(i)
            elif cmd == "]":
                j = stack.pop()
                jumps[i] = j
                jumps[j] = i
        pc = 0
        while pc < len(code):
            cmd = code[pc]
            if cmd == ">":
                self.pointer += 1
            elif cmd == "<":
                self.pointer -= 1
            elif cmd == "+":
                self.tape[self.pointer] = (self.tape[self.pointer] + 1) % 256
            elif cmd == "-":
                self.tape[self.pointer] = (self.tape[self.pointer] - 1) % 256
            elif cmd == ".":
                self.output.append(chr(self.tape[self.pointer]))
            elif cmd == "[" and self.tape[self.pointer] == 0:
                pc = jumps[pc]
            elif cmd == "]" and self.tape[self.pointer] != 0:
                pc = jumps[pc]
            pc += 1
        return "".join(self.output)
