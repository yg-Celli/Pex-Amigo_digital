import os
from flask import Flask, jsonify, request
# from flask_cors import CORS  # LINHA 1 REMOVIDA PARA O TESTE
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
# CORS(app, resources={r"/api/*": {"origins": "http://localhost:8000"}}) # LINHA 2 REMOVIDA PARA O TESTE

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

# (O resto do seu código de rotas continua igual...)
@app.route("/")
def home():
    return "API do Amigo Digital está no ar!"

@app.route("/api/categories", methods=['GET'])
def get_categories():
    try:
        response = supabase.table('categories').select('*').execute()
        return jsonify(response.data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/tutorials", methods=['GET'])
def get_tutorials_by_category():
    category_id = request.args.get('category_id')
    if not category_id:
        return jsonify({"error": "O ID da categoria é obrigatório"}), 400
    try:
        response = supabase.table('tutorials').select('*').eq('category_id', category_id).execute()
        return jsonify(response.data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/tutorial", methods=['GET'])
def get_tutorial_details():
    tutorial_id = request.args.get('id')
    if not tutorial_id:
        return jsonify({"error": "O ID do tutorial é obrigatório"}), 400
    try:
        response = supabase.table('tutorials').select('*').eq('id', tutorial_id).single().execute()
        return jsonify(response.data)
    except Exception as e:
        return jsonify({"error": "Tutorial não encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)