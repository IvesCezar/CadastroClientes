import streamlit as st
import banco

st.title("Captacao de Clientes")
st.write("Cadastro de Clientes")

with st.form("cadastro", clear_on_submit=True):
    nome = st.text_input("Nome do Cliente")
    cpf = st.text_input("CPF do Cliente")
    telefone = st.text_input("Digite o Numero de Telefone")
    enviar = st.form_submit_button("Cadastrar")

    if enviar:
        if not nome.strip():
            st.warning("Digite o nome do Cliente.")
        else:
            try:
                banco.cadastrar(nome.strip(), cpf, telefone)
                st.success("Cliente Cadastrado com Sucesso!")
            except Exception as erro:
                st.error(f"Nao foi possivel cadastrar o Cliente: {erro}")
