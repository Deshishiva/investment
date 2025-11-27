import hashlib

class ProofOfWork:
    def __init__(self, difficulty=3):
        self.difficulty = difficulty

    def mine_block(self, block):
        print(f"Mining block {block.index}...")
        while not block.hash.startswith("0" * self.difficulty):
            block.nonce += 1
            block.hash = block.calculate_hash()
        print(f"✅ Block {block.index} mined: {block.hash}")
        return block
