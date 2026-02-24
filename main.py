import requests
import json
from flask import Flask, render_template

app = Flask (__name__)

# utilizando classes 

class ListadeRepositorios():  #classe (os parametros serão adicionados ao colocar um usuario)
    def __init__(self, usuario): #init: conhecido como inicializador, reserva um espaço na memoria para o objeto e já seja executado com informações necessárias 
    #self swe refere ao objeto utilizado, sem ele a variável seria apenas uma função e desapareceria após o término 
        self._usuario = usuario

    def requisicao_api(self): #def define uma função
        resposta = requests.get(
            f'https://api.github.com/users/{self._usuario}/repos') #requests.get recebe como parametros a url da api 
        if resposta.status_code == 200:
            return resposta.json() #printa os dados do usuario
        else:
            return None
        
    @app.route('/')
    def index ():
        repositorios_sla = ListadeRepositorios('nadiaaoliverr')
        dados = repositorios_sla.requisicao_api()
        
        return render_template('index.html', repositorios=dados)
    
if __name__ == '__main__':
    app.run(debug=True)  