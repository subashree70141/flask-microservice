from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Flask Microservice is running successfully!"
    })

@app.route('/add', methods=['GET'])
def add():
    try:
        a = int(request.args.get('a'))
        b = int(request.args.get('b'))
        return jsonify({
            "result": a + b
        })
    except:
        return jsonify({
            "error": "Please provide valid numbers"
        }), 400

if __name__ == '__main__':
    app.run(debug=True)
