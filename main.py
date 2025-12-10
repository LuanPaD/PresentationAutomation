from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
from datetime import datetime
import os

import GeradorDeSlide

print("Seja muito bem-vind@ ao gerador de apresentações automático!\n")
tema = input("Qual o tema da pesquisa: ")
qtdeSlides = input("Qual a quantidade de slides desejada: ")
print("Obrigada pelas informações! Vamos seguir com a sua criação :D ")



driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

wait = WebDriverWait(driver, 10)
wait_home = wait.until(EC.presence_of_element_located((By.ID, "searchInput")))

wait.until(EC.presence_of_element_located((By.ID, "searchInput")))
input_pesquisa = driver.find_element(By.ID, "searchInput")
input_pesquisa.send_keys(tema)
input_pesquisa.send_keys(Keys.RETURN)

wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))

titulos = driver.find_elements(By.CLASS_NAME, "mw-heading2")

print("\nTÍTULOS ENCONTRADOS:\n")

title_list = []
for t in titulos:
    title_list.append(t.text)
    print("-", t.text)

driver.quit()

download_url = GeradorDeSlide.gerarSlide(f"Crie uma apresentação com {qtdeSlides} slides sobre os {tema} com os titulos {title_list}")
    
if download_url:
    print(f"Iniciando download da apresentação...")
    try:
        pasta_downloads = "downloads"
        if not os.path.exists(pasta_downloads):
            os.makedirs(pasta_downloads)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome_arquivo = f"{tema.replace(' ', '_')}_{timestamp}.pptx"
        caminho_arquivo = os.path.join(pasta_downloads, nome_arquivo)
        
        resposta = requests.get(download_url)
        resposta.raise_for_status()
        
        with open(caminho_arquivo, 'wb') as arquivo:
            arquivo.write(resposta.content)
        
        print(f"✓ Arquivo baixado com sucesso!")
        print(f" Salvo em: {os.path.abspath(caminho_arquivo)}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Erro ao baixar o arquivo: {e}")
    except Exception as e:
        print(f"✗ Erro ao salvar o arquivo: {e}")
else:
    print("✗ Nenhuma URL de download disponível")