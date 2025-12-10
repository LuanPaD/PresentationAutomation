import requests
import json
import random
from constants import API_KEYS, TEMAS

keys = API_KEYS


def sortear_item(lista):
    return random.choice(lista)

temaSlide = sortear_item(TEMAS)

def gerarSlide(contexto):
    url = "https://2slides.com/api/v1/slides/generate"

    payload = json.dumps({
      "themeId": temaSlide,
      "userInput": contexto,
      "responseLanguage": "pt",
      "mode": "sync"
    })

    key_index = 0
    response = None

    while key_index < len(keys):
        current_key = keys[key_index]
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {current_key}'
        }
        
        print(f"Tentando com chave {key_index + 1}/{len(keys)}...")
        response = requests.request("POST", url, headers=headers, data=payload)
        response_data = response.json()
        

        if response_data.get('success', False):
            print(f"✓ Sucesso com chave {key_index + 1}!")
            
            print(f"\nResposta: {json.dumps(response_data, indent=2)}\n")
            
            data = response_data.get('data', {})
            if isinstance(data, dict):
                download_url = (data.get('downloadLink') or
                               data.get('download_link') or
                               data.get('url') or
                               data.get('downloadUrl'))
            else:
                download_url = None
                
            if not download_url:
                download_url = (response_data.get('downloadLink') or
                               response_data.get('download_link') or
                               response_data.get('url') or
                               response_data.get('downloadUrl'))
            
            print(f"🔗 URL de Download: {download_url}\n")
            return download_url
        
        if 'Insufficient credits' in response_data.get('error', ''):
            print(f" Créditos insuficientes na chave {key_index + 1}. Tentando próxima...")
            key_index += 1
        else:
            print(f" Erro: {response_data.get('error', 'Erro desconhecido')}")
            break

    print("\n" + "="*50)
    print(response.text)

    return None

