from blockchain.ledger import Block
from blockchain.transactions import Transaction
from blockchain.pow_consensus import ProofOfWork

def test_blockchain_integration():
    t1 = Transaction("Alice", "Bob", 50)
    t2 = Transaction("Bob", "Charlie", 20)
    block = Block(1, [t1, t2], "0")
    pow = ProofOfWork(difficulty=2)
    mined_block = pow.mine_block(block)
    assert mined_block.hash.startswith("00")
