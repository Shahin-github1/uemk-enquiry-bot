from flask import Flask, request, jsonify
from flask_cors import CORS, cross_origin
from chatbot_module import chatbot

app = Flask(__name__)
CORS(app, supports_credentials=True)


@app.route("/chat", methods=["POST"])
@cross_origin(supports_credentials=True)
def chat():
    try:
        data = request.get_json(force=True)
        user_query = data["query"]

        # Call the chatbot function from your machine learning module
        chatbot_response = chatbot(user_query)
        response = {"response": chatbot_response}
        return jsonify(response)
    except Exception as e:
        # Log the error
        print(f"Error occurred: {e}")
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(port=5000, debug=True)
