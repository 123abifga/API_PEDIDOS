
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "Mi API de pedidos funciona correctamente",
        "estado": "Activo"
    })

@app.route("/api/pedidos", methods=["GET"])
def pedidos():
    lista_pedidos = [
        {
            "id": 1,
            "cliente": "Ana",
            "producto": "Laptop",
            "estado": "Pendiente"
        },
        {
            "id": 2,
            "cliente": "Carlos",
            "producto": "Teclado",
            "estado": "Entregado"
        }
    ]

    return jsonify(lista_pedidos)

if __name__ == "__main__":
    import os
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
