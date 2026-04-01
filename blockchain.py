import hashlib
import json
from time import time

class Blockchain:

    def __init__(self):
        self.chain = []
        self.voters = set()   # to prevent duplicate voting
        self.create_block(proof=1, previous_hash='0', vote=None)

    def create_block(self, proof, previous_hash, vote):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'proof': proof,
            'previous_hash': previous_hash,
            'vote': vote
        }
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def hash(self, block):
        encoded = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded).hexdigest()

    def is_voted(self, voter_id):
        return voter_id in self.voters

    def add_vote(self, voter_id, candidate):
        if self.is_voted(voter_id):
            return None   # already voted

        self.voters.add(voter_id)

        previous_block = self.get_previous_block()
        previous_hash = self.hash(previous_block)

        block = self.create_block(
            proof=1,
            previous_hash=previous_hash,
            vote={
                'voter_id': voter_id,
                'candidate': candidate
            }
        )
        return block