git import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Descargamos los diccionarios necesarios de NLTK (solo se descargan la primera vez)
print("Descargando herramientas de lenguaje (NLTK)...")
nltk.download('vader_lexicon', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

def analizar_sentimientos():
    print("Cargando los datos limpios...")
    try:
        # Leemos el archivo que guardamos en el paso anterior
        df = pd.read_csv('data/comentarios_limpios.csv')
    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo. Asegúrate de correr preprocessing.py primero.")
        return

    # Inicializamos el analizador de sentimientos VADER
    sia = SentimentIntensityAnalyzer()

    # Función para clasificar el sentimiento usando VADER
    def obtener_sentimiento(texto):
        if pd.isna(texto):
            return 'Neutral'
        
        # VADER nos da un puntaje compuesto (compound) entre -1 (muy negativo) y 1 (muy positivo)
        puntaje = sia.polarity_scores(str(texto))['compound']
        
        if puntaje >= 0.05:
            return 'Positivo'
        elif puntaje <= -0.05:
            return 'Negativo'
        else:
            return 'Neutral'

    print("Aplicando VADER para Análisis de Sentimientos...")
    
    # Aplicamos la función a nuestras ventajas y desventajas
    df['Sentimiento_Ventajas'] = df['Ventajas_Limpias'].apply(obtener_sentimiento)
    df['Sentimiento_Desventajas'] = df['Desventajas_Limpias'].apply(obtener_sentimiento)

    print("\n✅ ¡Análisis completado! Aquí están los resultados:")
    print("-" * 50)
    print(df[['Ventajas_Limpias', 'Sentimiento_Ventajas', 'Desventajas_Limpias', 'Sentimiento_Desventajas']])
    print("-" * 50)

    # Guardamos los resultados para la siguiente etapa de evaluación
    ruta_guardado = 'data/resultados_sentimientos.csv'
    df.to_csv(ruta_guardado, index=False, encoding='utf-8')
    print(f"💾 Resultados guardados en: {ruta_guardado}")

if __name__ == "__main__":
    analizar_sentimientos()
    