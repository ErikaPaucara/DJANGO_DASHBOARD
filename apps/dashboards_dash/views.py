from django.shortcuts import render
import markdown



# Create your views here.
def dash_dashboard_view(request):
    return render(request, 'dashboards_dash/dashboard.html',{})


def main_dashboard(request):
    context={}
    import plotly.express as px
    fig = px.bar(x=["a", "b", "c"], y=[1, 3, 2])
    plot_1 = fig.to_html(full_html=False)
    context['plot_1']=plot_1
    return render(request, 'dashboards_dash/main_dashboard.html',context=context)

import matplotlib.pyplot as plt

def mostrar_grafico(request):
    # 1. Crear el objeto Figure y Axes de Matplotlib
    fig, ax = plt.subplots(figsize=(8, 4))
    
    # Datos de ejemplo
    x = [1, 2, 3, 4, 5]
    y = [10, 15, 7, 20, 12]
    
    # 2. Generar la gráfica
    ax.bar(x, y, color='skyblue')
    ax.set_title('Gráfico de Barras Pyplot')
    ax.set_xlabel('Categorías')
    ax.set_ylabel('Valores')
    
    # 3. Guardar la gráfica en un buffer de memoria
    buf = io.BytesIO()
    # Guardar como PNG (o el formato que prefieras)
    plt.savefig(buf, format='png', bbox_inches='tight') 
        
    # 4. Codificar la imagen a Base64
    image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
    
    # Cerrar la figura para liberar memoria
    plt.close(fig) 
    
    # 5. Crear el URI de datos (data URI) para el tag <img>
    # urllib.parse.quote() se usa para asegurar que los caracteres especiales sean seguros para URLs
    grafico_uri = f'data:image/png;base64,{urllib.parse.quote(image_base64)}'
    
    context = {
        'grafico_data_uri': grafico_uri
    }
    
    return render(request, 'dashboards_dash/plt.html', context)

import seaborn as sns

def grafico_seaborn_view(request):

    # 1. preparar datos
    df = sns.load_dataset('iris')
    # 2. crear figura y ejes
    g = sns.jointplot(data=df, x='sepal_length', y='sepal_width', hue='species',kind='scatter',height=6,ratio=5)
    # 3. guardar la figura en un buffer de memoria
    g.fig.suptitle('Gráfico de dispersión con Seaborn', y=1.02)
    # Guardar la figura en un buffer de memoria
    buf = io.BytesIO()
    g.fig.savefig(buf, format='png', bbox_inches='tight')

    # 4. Codificar la imagen a Base64
    image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')

    # Cerrar la figura para liberar memoria
    plt.close(g.fig)
    buf.close()

    grafico_uri = f'data:image/png;base64,{urllib.parse.quote(image_base64)}'
    # 5. Crear el URI de datos (data URI) para el tag <img>


    markdown_text = """
    ### **Interpretación del Gráfico** 📊
    Este *JointPlot* es crucial para el análisis de los datos **Iris**.

    1.  **Dispersión Central:** Muestra la relación directa entre la longitud (`sepal_length`) y el ancho (`sepal_width`) del sépalo. Observamos una **separación clara** entre las especies.
    2.  **Distribuciones Marginales:** Los histogramas en los bordes indican la frecuencia de cada variable de forma independiente. Por ejemplo, la especie *setosa* tiende a tener un sépalo más corto pero ancho.

    > **Conclusión:** El ancho y la longitud del sépalo son buenos **indicadores** para clasificar la especie.
    """
    html_content = markdown.markdown(markdown_text)
    context = {
        'grafico_seaborn_url':grafico_uri,
        'descripcion_html': html_content
    }
    return render(request, 'dashboards_dash/seaborn.html', context)

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import io
import urllib.parse
import base64
import markdown
from django.shortcuts import render

# Función auxiliar para generar y codificar un gráfico
def generar_grafico_uri(fig_object):
    """Guarda un objeto figure de Matplotlib/Seaborn en Base64."""
    buf = io.BytesIO()
    fig_object.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig_object) 
    image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
    buf.close() 
    return f'data:image/png;base64,{urllib.parse.quote(image_base64)}'

def multipage_dashboard(request):
    df = sns.load_dataset("titanic") # Nuevo dataset para variedad

    # --- Gráfico 1: JointPlot (complejo) ---
    g1 = sns.jointplot(data=df, x="age", y="fare", hue="sex", kind="scatter", height=5)
    g1.fig.suptitle("Relación Edad vs. Tarifa", y=1.02)
    uri_g1 = generar_grafico_uri(g1.fig)
    
    # --- Gráfico 2: BarPlot (para reportes de negocio) ---
    fig2, ax2 = plt.subplots(figsize=(7, 3))
    sns.barplot(x="class", y="survived", data=df, ax=ax2, palette=['#000000', '#AAAAAA', '#777777']) # Paleta IBCS
    ax2.set_title('Tasa de Supervivencia por Clase', fontsize=10)
    ax2.set_ylabel('Tasa de Supervivencia (%)', fontsize=8)
    ax2.set_xlabel('Clase', fontsize=8)
    ax2.tick_params(axis='both', which='major', labelsize=8)
    uri_g2 = generar_grafico_uri(fig2)

    # --- Contenido Markdown (Interpretación) ---
    markdown_text = """
### **Comentarios Ejecutivos (IBCS)**
El análisis de supervivencia muestra que la **Primera Clase** tuvo la tasa más alta de supervivencia, lo cual es relevante para el análisis de costos. La correlación entre la edad y la tarifa pagada es **baja** en general.
"""
    html_content = markdown.markdown(markdown_text)
    
    context = {
        'grafico_uri_1': uri_g1,
        'grafico_uri_2': uri_g2,
        'descripcion_html': html_content,
        'titulo_reporte': 'Reporte de Indicadores Clave - Q3 2025'
    }
    
    return render(request, 'dashboards_dash/multipage.html', context)