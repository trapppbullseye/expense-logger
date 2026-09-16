from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="expense-logger", desc="Log and categorize daily expenses")
@app.route('/api/health') def health(): return jsonify({"app":"expense-logger","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
