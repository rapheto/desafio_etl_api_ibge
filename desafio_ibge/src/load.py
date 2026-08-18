import json
import os

class Load():
    def __init__(self):
        pass    
    
    def load_json(self, nome_doc:str, data, pasta="json"):
        """Salva os dados em um arquivo JSON na pasta especificada.
        load_json("nome_do_arquivo", dado_ser_salvo(json), "caminho/nome da pasta")
        
        
        Args:
            nome_doc (str): Nome do arquivo (sem o .json)
            data (dict/list): Dados a serem salvos
            pasta (str): Caminho da pasta onde o arquivo será salvo. Padrão: "dados"
        """
        
        folder_json = os.path.join(pasta, f"{nome_doc}.json")
        with open(folder_json, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)