
from http.server import BaseHTTPRequestHandler, HTTPServer

PAGE = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Application CI/CD</title>
</head>
<body>
    <h1>Bienvenue dans notre application CI/CD !</h1>
    <p>Cette application est déployée automatiquement avec Jenkins et Docker.</p>
    <p>Statut : Application opérationnelle.</p>
<p>Déploiement automatique CI/CD testé avec succès.</p>
</body>
</html>
"""


class AppHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE.encode("utf-8"))


def run():
    server = HTTPServer(("0.0.0.0", 5000), AppHandler)
    print("Application démarrée sur le port 5000")
    server.serve_forever()


if __name__ == "__main__":
    run()
