from flask import Flask, Response, request
import requests

app = Flask(__name__)

BASE_URL = "https://picviewer.umov.me/Pic/GetImage"

@app.route("/<image_id>.jpg")
def proxy_image(image_id):
    # token vem como parâmetro na URL
    token = request.args.get("token")
    if not token:
        return Response("Token é obrigatório. Ex: /123.jpg?token=xxxx", status=400)

    # monta a URL original
    url = f"{BASE_URL}?id={image_id}&token={token}"
    resp = requests.get(url, stream=True)

    if resp.status_code != 200:
        return Response("Imagem não encontrada", status=404)

    # devolve a imagem como jpeg
    return Response(resp.content, mimetype="image/jpeg")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
