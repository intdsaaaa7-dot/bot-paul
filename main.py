from flask import Flask, render_template, request, redirect
import pymongo

app = Flask(__name__)

# ================= CONFIGURARE =================
MONGO_URL = "MONGODB_URL_AICI"
db = pymongo.MongoClient(MONGO_URL).bot_database
settings_col = db.config
# ===============================================

@app.route('/')
def index():
    # Luăm prefixul actual să-l afișăm pe site
    conf = settings_col.find_one({"id": "bot_config"}) or {"prefix": "."}
    return render_template('index.html', config=conf)

@app.route('/update', methods=['POST'])
def update():
    # Salvăm noul prefix trimis din formularul de pe site
    new_p = request.form.get('prefix')
    settings_col.update_one({"id": "bot_config"}, {"$set": {"prefix": new_p}}, upsert=True)
    return redirect('/')

if __name__ == "__main__":
    app.run(port=5000, debug=True)