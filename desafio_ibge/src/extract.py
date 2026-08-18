import requests

class Extract():
    def __init__(self):
        pass    
    
    def extract_pnadc(self, periodo:str, variavel:str, sexo:str, local:str):
        """Extrator dinâmico de dados da API do IBGE

        Args:
            periodo (str): Código do período IBGE - 201201|201202|201203|201204|202504|202601|202602
            variavel (str): Código variável IBGE - 4096|4099|12466
            sexo (str): Código de sexo IBGE - "5" (mulheres) | "4" (homens) | "6794" (total) | "all"
            local (str): Código do local IBGE - "N3[26]" (pernambuco)

        Returns:
            json: Dados da API do IBGE
        """
        
        url = f"https://servicodados.ibge.gov.br/api/v3/agregados/4093/periodos/{periodo}/variaveis/{variavel}?localidades={local}&classificacao=2[{sexo}]"
        resp = requests.get(url)
        data = resp.json()
        
        return data
        