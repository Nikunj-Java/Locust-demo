from flask import Flask

app=Flask(__name__)

#http://localhost:5000/
@app.route("/")
def home():
    return "Hello Performance Testing!"

#http://localhost:5000/health
@app.route("/health")
def health():
    return {"status":"ok"}

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)