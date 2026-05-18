from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<h1>Hello World - Flask na Azure!</h1><p>Aplicação publicada com CI/CD pelo GitHub Actions.</p>"

@app.route("/health")
def health():
    return {"status": "ok", "mensagem": "Aplicação Flask funcionando"}

if __name__ == "__main__":
    app.run(debug=True)