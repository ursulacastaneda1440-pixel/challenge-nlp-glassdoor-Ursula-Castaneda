import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import CountVectorizer

def graficar_ngramas(columna='Ventajas_Limpias', n=1):
    df = pd.read_csv('data/comentarios_limpios.csv')
    
    # Configuramos para buscar combinaciones de 2 palabras (Bigramas)
    cv = CountVectorizer(ngram_range=(n, n))
    # --- PARCHE DE SEGURIDAD NLP ---
    textos_limpios = df[columna].dropna().astype(str)
        # Filtramos textos que hayan quedado casi vacíos tras limpiar la basura de Kaggle
    textos_limpios = textos_limpios[textos_limpios.str.len() > 3] 
        

    words_matrix = cv.fit_transform(textos_limpios)

    # Sumamos las frecuencias
    counts = pd.DataFrame(words_matrix.sum(axis=0), 
                        columns=cv.get_feature_names_out()).T
    counts.columns = ['frecuencia']
    counts = counts.sort_values(by='frecuencia', ascending=False).head(10)
    
    # Crear la gráfica
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts['frecuencia'], y=counts.index, palette='viridis')
    plt.title(f'Top {n}-gramas más comunes en {columna}')
    
    # Guardar la imagen como pide el profe (Artifact)
    plt.savefig('data/ngramas_plot.png')
    print("✅ Gráfica de N-gramas guardada en data/ngramas_plot.png")
    plt.show()

if __name__ == "__main__":
    graficar_ngramas()


