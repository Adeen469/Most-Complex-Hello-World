import hashlib
import time


class Block:
    def __init__(self, index, stage, data, previous_hash):
        self.index = index
        self.stage = stage
        self.data = data
        self.previous_hash = previous_hash
        self.timestamp = time.time()
        self.nonce = 0
        self.hash = self.compute_hash()

    def compute_hash(self):
        content = (
            f"{self.index}{self.stage}{self.data}{self.previous_hash}"
            f"{self.timestamp}{self.nonce}"
        )
        return hashlib.sha256(content.encode()).hexdigest()

    def mine(self, difficulty):
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.compute_hash()
        return self


class Blockchain:
    def __init__(self, difficulty=4):
        self.difficulty = difficulty
        self.blocks = []
        genesis = Block(0, "genesis", "Hello World chain begins", "0" * 64)
        self.blocks.append(genesis.mine(self.difficulty))
        print(
            f"block 0 genesis mined nonce {genesis.nonce} "
            f"hash {genesis.hash[:16]}..."
        )

    def add_block(self, stage, data):
        previous = self.blocks[-1]
        block = Block(len(self.blocks), stage, str(data), previous.hash)
        block.mine(self.difficulty)
        self.blocks.append(block)
        print(
            f"block {block.index} {stage} mined nonce {block.nonce} "
            f"hash {block.hash[:16]}..."
        )
        return block

    def verify(self):
        target = "0" * self.difficulty
        for position, block in enumerate(self.blocks):
            if block.hash != block.compute_hash():
                return False
            if not block.hash.startswith(target):
                return False
            if position > 0 and block.previous_hash != self.blocks[position - 1].hash:
                return False
        return True
