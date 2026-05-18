from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello from DevSecOps Pipeline!",
        "status": "running",
        "version": "2.0.0"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/info')
def info():
    return jsonify({
        "app": "devsecops-demo",
        "author": "Mihir Verma",
        "pipeline": ["Jenkins", "Docker", "SonarQube", "Trivy", "ArgoCD"]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
