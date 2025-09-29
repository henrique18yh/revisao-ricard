from flask import Flask



            
# ---SOMA---
app=Flask(__name__)

@app.route('/login/<nome>/<int:idade>')
def login(nome,idade):
    return "{}, Bem Vindo! Sua idade é{}".format(nome,idade)

@app.route('/soma/<int:n1>/<int:n2>')
def soma(n1,n2):
    return "O resultado da soma é:{}".format(n1+n2)

@app.route("/subtracao")
def subtracao(n1,n2):

    return "O resultado da soma é:{}".format(n1-n2)
@app.route("/divisão")

def divisao(n1,n2):
    return "O resultado da soma é:{}".format(n1,n2)

def multiplicação(n1,n2):
    return "O resultado da soma é:{}".format(n1,n2)

if __name__ == '__main__':
    app.run(debug=True)



