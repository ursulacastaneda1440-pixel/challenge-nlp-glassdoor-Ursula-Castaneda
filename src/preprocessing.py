import pandas as pd
import time
import random
import os
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

def scrape_glassdoor(url):
    print("Iniciando navegador Edge...")
    
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    driver = webdriver.Edge(options=options)
    ventajas_list = []
    desventajas_list = []

    try:
        driver.get(url)
        time.sleep(random.uniform(6, 9))

        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(3)

        pros_elements = driver.find_elements(By.CSS_SELECTOR, "[data-test='pros'], .pros")
        cons_elements = driver.find_elements(By.CSS_SELECTOR, "[data-test='cons'], .cons")

        for p in pros_elements:
            texto = p.text.strip()
            if len(texto) > 10:
                ventajas_list.append(texto)
        
        for c in cons_elements:
            texto = c.text.strip()
            if len(texto) > 10:
                desventajas_list.append(texto)

        print(f"Extraccion finalizada: {len(ventajas_list)} registros encontrados.")

    except Exception as e:
        print("Error en el proceso de navegacion.")

    finally:
        driver.quit()

    if len(ventajas_list) < 20:
        print("Volumen insuficiente. Integrando dataset de Kaggle como fuente primaria...")
        try:
            kaggle_path = os.path.join('data', 'glassdoor_kaggle.csv')
            # 🔴 AQUI ESTA EL CAMBIO: Agregamos encoding='latin1'
            df_kaggle = pd.read_csv(kaggle_path, encoding='latin1', sep=None, engine='python')
        
            
            col_pros = 'Ventajas'
            col_cons = 'Desventajas'
            
            df_sample = df_kaggle.dropna(subset=[col_pros, col_cons]).sample(n=30, random_state=42)
            
            ventajas_list.extend(df_sample[col_pros].astype(str).tolist())
            desventajas_list.extend(df_sample[col_cons].astype(str).tolist())
            
            print("Datos de Kaggle integrados correctamente.")
        except FileNotFoundError:
            print("Archivo 'glassdoor_kaggle.csv' no encontrado.")
        except Exception as e:
            print(f"Error al procesar el archivo de Kaggle: {e}")
            # 🔴 AQUI ESTA EL CAMBIO: Eliminamos la linea de print("COLUMNAS DETECTADAS...") que causaba el UnboundLocalError
        

    min_size = min(len(ventajas_list), len(desventajas_list))
    df = pd.DataFrame({
        'Ventajas': ventajas_list[:min_size], 
        'Desventajas': desventajas_list[:min_size]
    })
    
    stop_words = set(stopwords.words('spanish'))
    stop_words_en = set(stopwords.words('english'))
    all_stopwords = stop_words.union(stop_words_en)
    
    lemmatizer = WordNetLemmatizer()

    def clean_text(text):
        text = str(text).lower()
        text = re.sub(r'[^\w\s]', '', text)
        words = text.split()
        return " ".join([lemmatizer.lemmatize(w) for w in words if w not in all_stopwords])

    df['Ventajas_Limpias'] = df['Ventajas'].apply(clean_text)
    df['Desventajas_Limpias'] = df['Desventajas'].apply(clean_text)
    
    if not os.path.exists('data'):
        os.makedirs('data')
        
    df.to_csv('data/comentarios_limpios.csv', index=False)
    print(f"Pipeline completado. Archivo final guardado con {len(df)} filas.")

if __name__ == "__main__":
    url_target = "https://www.glassdoor.com.mx/Opiniones/Google-Opiniones-E9079.htm"
    scrape_glassdoor(url_target)
    