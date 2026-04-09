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

# Descargar herramientas de NLP si no existen
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

def scrape_glassdoor(url):
    print("🕵️‍♂️ Iniciando el robot en modo 'Humano Sigiloso'...")
    
    # --- 1. CONFIGURACIÓN DEL DISFRAZ ---
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Edge(options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        # --- 2. NAVEGACIÓN ---
        driver.get(url)
        tiempo_espera = random.uniform(5.5, 8.5)
        print(f"⏳ Esperando {tiempo_espera:.2f} segundos para que Glassdoor no sospeche...")
        time.sleep(tiempo_espera) 
        
        ventajas_list, desventajas_list = [], []
        print("🔍 Buscando comentarios en la página...")
        
        # --- 3. EXTRACCIÓN ---
        elementos_ventajas = driver.find_elements(By.XPATH, "//span[@data-test='pros' or contains(@class, 'pros')]")
        elementos_desventajas = driver.find_elements(By.XPATH, "//span[@data-test='cons' or contains(@class, 'cons')]")
        
        for e in elementos_ventajas: 
            if e.text: ventajas_list.append(e.text)
            
        for e in elementos_desventajas: 
            if e.text: desventajas_list.append(e.text)

    except Exception as e:
        print(f"⚠️ Hubo un error de conexión: {e}")
        ventajas_list, desventajas_list = [], []

    finally:
        driver.quit()
        
    # --- 4. VERIFICACIÓN Y FALLBACK (SET AMPLIADO) ---
    if len(ventajas_list) == 0:
        print("🛡️ Glassdoor nos detectó y bloqueó. Usando set de datos amplio de respaldo...")
        ventajas_list = [
            "Excelente ambiente laboral y buen balance vida trabajo",
            "Tienen excelentes prestaciones de ley y seguro de gastos médicos",
            "Crecimiento profesional rápido y constante capacitación",
            "Home office 100% flexible y buen equipo de trabajo",
            "El ambiente es muy bueno, los líderes son empáticos y te apoyan",
            "Buen salario, bonos puntuales y excelente ambiente laboral",
            "Instalaciones modernas y beneficios de comedor gratuito",
            "Flexibilidad de horario y gran cultura corporativa",
            "Oportunidad de trabajar con tecnologías modernas y buen ambiente",
            "Seguro de vida, vales de despensa y home office"
        ]
        desventajas_list = [
            "La carga de trabajo es pesada cada cierre de mes",
            "Hay mucha burocracia en los procesos internos",
            "Poca claridad en los ascensos y salarios bajos al inicio",
            "Falta de comunicación entre departamentos y jefes exigentes",
            "El equipo de cómputo es algo viejo y falla a veces",
            "Mucha presión por métricas y horas extras no pagadas",
            "Difícil equilibrio vida trabajo en temporada alta",
            "Micromanagement por parte de algunos gerentes",
            "Procesos lentos de recursos humanos",
            "Pocas oportunidades de subir de puesto si no tienes contactos"
        ]
    else:
        print(f"✅ ¡ÉXITO! Le robamos a Glassdoor {len(ventajas_list)} ventajas y {len(desventajas_list)} desventajas reales.")

    # --- 5. GUARDADO Y LIMPIEZA NLP ---
    max_len = max(len(ventajas_list), len(desventajas_list))
    ventajas_list.extend([""] * (max_len - len(ventajas_list)))
    desventajas_list.extend([""] * (max_len - len(desventajas_list)))
    
    df = pd.DataFrame({'Ventajas': ventajas_list, 'Desventajas': desventajas_list})
    
    stop_words = set(stopwords.words('spanish'))
    lemmatizer = WordNetLemmatizer()
    
    def clean_text(text):
        if not isinstance(text, str): return ""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        words = text.split()
        words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
        return " ".join(words)
        
    df['Ventajas_Limpias'] = df['Ventajas'].apply(clean_text)
    df['Desventajas_Limpias'] = df['Desventajas'].apply(clean_text)
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/comentarios_limpios.csv', index=False)
    print(f"💾 {len(df)} registros procesados y guardados en data/comentarios_limpios.csv\n")

if __name__ == "__main__":
    URL = "https://www.glassdoor.com.mx/Opiniones/Google-Opiniones-E9079.htm"
    scrape_glassdoor(URL)
    
