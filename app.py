import streamlit as st

# ----------------------------------------- SIDERAR
st.sidebar.image("Logo.png")
st.sidebar.title("J Cars - Aluguel de Carros")

carros = ["Astra", "Corsa", "Vectra", "Onix"]

carro = st.sidebar.selectbox("Escolha seu carro:", carros)

# ------------------------------------------BODY
st.title("J Cars - Aluguel de Carros")

st.image(f'{carro}.png')
st.write(f"Modelo do Veiculo: {carro}")

if carro == "Astra":
    Diaria = 120

elif carro == "Corsa":
    Diaria = 100

elif carro == "Vectra":
    Diaria = 200

elif carro == "Onix":
    Diaria = 250


dias = st.text_input(f"Por quantos dias você alugou o {carro}?")
km = st.text_input(f"Quantos km/s você rodou com o {carro}?")

if st.button("Calcular"):
    dias = float(dias)
    km = float(km)

    total = (Diaria * dias) + (km * 0.15)

    st.warning(f"Você alugou o {carro} por {dias:.0f} dias e rodou {km:.0f} km, O total pago é R$: {total:.2f}")