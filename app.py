import streamlit as st 
import numpy as np
import pandas as pd


st.set_page_config(page_title="BizIntelligence Aroma & Grano", layout="wide")
st.title("📊 BI Dashboard: Aroma & Grano")

# --- CARGA PROFESIONAL ---
@st.cache_data
def cargar_inventario():
    # Usamos low_memory=False para archivos grandes (en este caso es pequeño pero es buena práctica)
    return pd.read_csv("ventas_pro.csv")

df = cargar_inventario()

# --- SONDEO INICIAL (Teoría en acción) ---
st.header("🔍 1. Sondeo de Categorías")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Productos Únicos", df['producto'].nunique())
    
with col2:
    st.write("Tipos de productos encontrados:")
    st.write(df['tipo'].unique())

with col3:
    st.write("Frecuencia de ventas por producto:")
    st.write(df['producto'].value_counts())
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):",  value="""  Este proceso se define una función de memoria como buena practica para cargar el archivo, después hacemos una introspección en el nombre de las columnas para luego hacer el dashboard con las columnas correspondientes  y filtramos por elementos únicos   """, key="reflexion_paso_2")


st.divider()
st.header("🛠️ 2. Motor de Limpieza")

# PASO A: Eliminar Duplicados (Vimos el ID 2 y 10 repetidos en el CSV)
df = df.drop_duplicates(subset=['id'])

# PASO B: Corregir Tipos de Datos
# El CSV tiene el ID 12 con cantidad "1" entre comillas (texto). Lo forzamos a número.
df['cantidad'] = pd.to_numeric(df['cantidad'], errors='coerce')

# PASO C: Rellenar Nulos (NaN)
# Si no sabemos la cantidad, asumiremos que se vendió 1 unidad.
df['cantidad'] = df['cantidad'].fillna(1)

st.success("✅ Limpieza automátizada: Duplicados removidos, números corregidos y nulos rellenados.")
st.dataframe(df)
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):",  value="""  Eliminamos los ids que venian duplicados, luego hacemos una conversion para convertir la cantidad de 1 en string a entero , luego rellenamos los campos nulos con 1 """,  key="reflexion_paso_3")



st.divider()
st.header("✨ 3. Transformación de Reporte")

# Calculamos el subtotal primero
df['Ingreso_Bruto'] = df['precio'] * df['cantidad']

# CREAMOS UNA VISTA LIMPIA PARA EL REPORTE
# Renombramos y ordenamos de mayor ingreso a menor
reporte_ejecutivo = df.rename(columns={
    'id': 'ID Pedido',
    'producto': 'Producto',
    'Ingreso_Bruto': 'Venta Total ($)'
}).sort_values(by='Venta Total ($)', ascending=False)

st.write("Top de ventas del mes (Ordenado):")
st.dataframe(reporte_ejecutivo[['ID Pedido', 'Producto', 'Venta Total ($)']].head(10))
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):", value="""  Primero multiplicamos las columnas producto y venta total, después renombramos los nombres de las columnas (producto, id) y creamos una nueva columna llamada Venta total($) y metemos los valores de la multiplicación ya mencionada, luego organizamos los valores de la columna Venta Total($) de mayor a menor.  """, key="reflexion_paso_4")

st.sidebar.header("⚙️ Panel de Auditoría")

# Filtro multi-selección
ciudades_filtro = st.sidebar.multiselect(
    "Filtrar por Tipo:",
    options=df['tipo'].unique(),
    default=df['tipo'].unique()
)

# Filtro Slider
monto_min = st.sidebar.slider("Ver ventas superiores a ($):", 0, 100, 0)

# APLICACIÓN DE LÓGICA FILTRADO (AND)
# Que pertenezca al tipo seleccionado Y supere el monto mínimo
df_final = df[(df['tipo'].isin(ciudades_filtro)) & (df['Ingreso_Bruto'] >= monto_min)]

st.subheader("📋 Pedidos Filtrados")
st.table(df_final)
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):", value="""  Primero creamos un filtro de la columna de tipo que solo tiene dos tipos (Bebida y Comida), luego que creamos un sidebar.slide que va a ser un tipo de condicional, por ejempl o si ponemos 30 va a aparecer los datos que su ingreso bruto sea igual o mayor al slider  """, key="reflexion_paso_5")




st.divider()
st.header("📈 4. Análisis Agregado")

# Agrupamos por tipo y sumamos ingresos
resumen = df.groupby('tipo')['Ingreso_Bruto'].agg(['sum', 'count', 'mean']).round(1)
st.write(resumen)

st.bar_chart(resumen['sum'])
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):", value="""  primero que se hace es agrupar por los tipos que hay, luego agregamos las funciones integradas como columnas y se añade una funcion para los decimales. Despues creamos un diagrama de barras de la columna 'sum' del ingreso bruto de cada tipo, asi graficando la comida hasta 300 y la bebida hasta 105 """, key="reflexion_paso_6")




# Tabla de ejemplo de proveedores
proveedores = pd.DataFrame({
    'producto': ['Espresso', 'Latte', 'Capuccino', 'Muffin', 'Cold Brew', 'Pastel de Chocolate'],
    'Proveedor': ['Granos del Cauca', 'Lácteos Central', 'Lácteos Central', 'Trigo & Sal', 'Refrescantes S.A.', 'Delicias Doña Ana']
})

# Fusión (Merge)
df_maestro = pd.merge(df, proveedores, on='producto', how='left')

st.header("🏢 Contacto de Proveedores por Pedido")
st.dataframe(df_maestro[['id', 'producto', 'Proveedor']])
st.text_area("✍️ Tu explicación (Propias palabras, sin IA):", value=""" lo primero que hacemos es hacer una fusión donde ponemos los proveedores segun el producto y indicamos que se organice como esta en el dataframe  """, key="reflexion_paso_7")