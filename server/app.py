from flask import Flask, request, jsonify
from flask_cors import CORS
from decision_tree import build_tree

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests

# Initialize the decision tree and a session-like pointer
tree = build_tree()
current_node = {"node": tree}

@app.route("/start", methods=["GET"])
def start_game():
    current_node["node"] = tree
    return jsonify({"question": current_node["node"].question, "is_q" : True})

@app.route("/answer", methods=["POST"])
def ask_question():
    data = request.get_json()
    answer = data.get("answer")

    node = current_node["node"]

    # Move to next node based on answer
    if answer == "yes":
        node = node.yes
    elif answer == "no":
        node = node.no

    current_node["node"] = node

    # Return guess or next question
    if node.is_leaf():
        return jsonify({"guess": node.guess, "is_q" : False})
    else:
        return jsonify({"question": node.question, "is_q" : True})

@app.route("/reset", methods=["GET"])
def reset_game():
    current_node["node"] = tree
    return jsonify({"message": "Game reset."})

if __name__ == "__main__":
    app.run(debug=True)

