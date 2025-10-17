import hashlib
class Blockchain:
    def proof_of_work(self,last_proof):
        proof = 0
        while not self.valid_proof(last_proof,proof):
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f"{last_proof}{proof}".encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        # print(guess_hash)
        return guess_hash[:4] == "0000"

blockchain = Blockchain()
last_proof = 100
new_proof = blockchain.proof_of_work(last_proof)
print(f"Proof found: {new_proof}")
print(f"Is valid {blockchain.valid_proof(last_proof,new_proof)}")

'''
O/P

Proof found: 35293
Is valid True
'''