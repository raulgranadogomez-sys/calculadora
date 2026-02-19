import streamlit as st

# 1. Configuración de la página
st.set_page_config(page_title="Calculadora de rebajas", page_icon="🏷️")

# Título y Descripción
st.title("🤑💸 Calculadora de revajas")
st.markdown("Introduce el precio y el descuento para calcular el precio final.")
st.write("---")  # Línea separadora

# 2. Entrada de Datos (Barra Lateral)
st.sidebar.header("Datos del producto")

precio = st.sidebar.number_input(
    "Precio original (€)",
    min_value=0.0,
    max_value=100000000.0,
    value=50.0
)

descuento = st.sidebar.slider(
    "Descuento (%)",
    0, 100, 20
)
if 10 <= descuento <= 19:
    st.error("😬 Mal descuento")
elif 20 <= descuento <= 39:
    st.info("👍 Buen descuento")
elif 40 <= descuento <= 89:
    st.success("🔥 Gran descuento")
elif 90 <= descuento <= 100:
    st.success("🚀💥 ¡Descuento histórico!")
else:
    st.warning("Sin descuento o descuento muy bajo")

# 3. Botón de Cálculo y Lógica
if st.button("Calcular ahora"):

    # Fórmula: precio final tras aplicar descuento
    precio_final = precio * (1 - descuento / 100)
    ahorro = precio - precio_final

    # 4. Mostrar Resultado con Diseño
    col1, col2 = st.columns(2)

    with col1:
        st.metric(label="Precio final:", value=f"{precio_final:.2f} €")

    with col2:
        st.metric(label="Ahorro:", value=f"{ahorro:.2f} €")

    # Extra: Mostrar la fórmula usada (LaTeX)
    st.write("---")
    st.info("Fórmula matemática utilizada:")
    st.latex(r''' Precio\ final = Precio\ original \times (1 - \frac{descuento}{100}) ''')
