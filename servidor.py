import tornado.ioloop
import tornado.web
import sqlite3


# --------------------- CONEXÃO COM O BANCO ---------------------
def conexao_db(query, valores=None):
    conexao = sqlite3.connect("db/sqlite3.db")
    cursor = conexao.cursor()

    try:
        if valores:
            cursor.execute(query, valores)
        else:
            cursor.execute(query)

        resultado = cursor.fetchall()  # professor usa fetchall SEMPRE
        conexao.commit()
        return resultado

    except Exception as e:
        raise e

    finally:
        conexao.close()


# --------------------- HANDLERS ---------------------

class Login(tornado.web.RequestHandler):

    def get(self):
        self.render("login.html", erro="")

    def post(self):
        nome = self.get_argument("nome")
        email = self.get_argument("email")
        contato = self.get_argument("contato")

        query = "INSERT INTO contatos (nome, email, contato) VALUES (?, ?, ?)"
        valores = (nome, email, contato)

        try:
            conexao_db(query, valores)   # INSERE — ignore o retorno
            self.redirect("/contato")    # VAI PARA OUTRA PÁGINA
        except:
            self.render("login.html", erro="Erro ao salvar os dados.")


class Contato(tornado.web.RequestHandler):
    def get(self):
        self.render("contato.html")


# --------------------- ROTAS ---------------------
app = tornado.web.Application([
    (r"/", Login),
    (r"/contato", Contato),
],
template_path="templates"
)


# --------------------- RUN SERVER ---------------------
if __name__ == "__main__":
    print("Servidor rodando em http://localhost:8888 ...")
    app.listen(8888)
    tornado.ioloop.IOLoop.current().start()
