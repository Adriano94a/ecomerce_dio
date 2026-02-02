import streamlit as st
from services.db_service import create_table, get_connection
from services.storage_service import salvar_imagem

create_table()

st.title("Mini E-commerce (Simulação Azure)")

nome = st.text_input("Nome do produto")
descricao = st.text_area("Descrição")
preco = st.number_input("Preço", min_value=0.0)
imagem = st.file_uploader("Imagem do produto", type=["png", "jpg"])

if st.button("Salvar Produto"):
    if nome and imagem:
        imagem_path = salvar_imagem(imagem)

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, descricao, preco, imagem_url) VALUES (?, ?, ?, ?)",
            (nome, descricao, preco, imagem_path)
        )
        conn.commit()
        conn.close()

        st.success("Produto cadastrado com sucesso")

st.subheader("Produtos cadastrados")

conn = get_connection()
cursor = conn.cursor()
for row in cursor.execute("SELECT nome, preco FROM produtos"):
    st.write(f"{row[0]} - R$ {row[1]}")
conn.close()
