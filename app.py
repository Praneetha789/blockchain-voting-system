from flask import Flask, jsonify, request, render_template
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

# 🏠 Home Page
@app.route('/')
def home():
    return render_template('index.html')


# 🗳️ Vote API
@app.route('/vote', methods=['POST'])
def vote():
    data = request.get_json()

    voter_id = data.get('voter_id')
    candidate = data.get('candidate')

    if not voter_id or not candidate:
        return jsonify({"error": "Missing data"}), 400

    block = blockchain.add_vote(voter_id, candidate)

    if block is None:
        return jsonify({"message": "You have already voted!"}), 400

    return jsonify({
        "message": "Vote successfully added!",
        "block": block
    }), 201


# 🔗 Get Blockchain
@app.route('/chain', methods=['GET'])
def get_chain():
    return jsonify({
        "length": len(blockchain.chain),
        "chain": blockchain.chain
    }), 200


# 📊 Results
@app.route('/results', methods=['GET'])
def results():
    result = {}

    for block in blockchain.chain:
        vote = block['vote']
        if vote:
            candidate = vote['candidate']
            result[candidate] = result.get(candidate, 0) + 1

    return jsonify(result), 200


# 🔄 Reset Voting
@app.route('/reset', methods=['POST'])
def reset():
    blockchain.chain = []
    blockchain.voters = set()
    blockchain.create_block(proof=1, previous_hash='0', vote=None)
    return jsonify({"message": "Voting reset successful!"})


# ▶️ Run
if __name__ == '__main__':
    app.run(debug=True)