import streamlit as st
import os


st.set_page_config(page_title="Portfólio - Ellen Kauane", page_icon="🏐", layout="centered")

st.title("Portfólio Pessoal - Ellen Kauane")
st.subheader("Bem-vindo(a) à minha página!")
st.write("Aqui você vai conhecer um pouco sobre quem eu sou, minha trajetória no curso técnico, meus interesses fora das telas e testar algumas ferramentas interativas feitas em Python.")

st.divider()

st.header("Sobre mim")

col_texto, col_imagem = st.columns([2, 1])

with col_texto:
    st.write(
        "Olá! Meu nome é Ellen Kauane e atualmente estou na reta final do ensino médio técnico, cursando o 3º ano (6º semestre) de Informática. "
        "Diferente do estereótipo clássico da área, não sou apaixonada por programação ou tecnologia, mas encaro o curso como uma excelente bagagem de aprendizado e lógica. "
        "No meu dia a dia, prefiro atividades dinâmicas e que me ajudem a relaxar e desconectar da rotina escolar. "
        "Gosto muito de esportes, música e momentos de lazer com jogos digitais, buscando sempre equilibrar minhas responsabilidades acadêmicas com o que me faz bem. "
        "Este portfólio foi desenvolvido como projeto prático para reunir minhas experiências atuais e demonstrar o funcionamento de uma aplicação web."
    )

with col_imagem:
    if os.path.exists("perfil.jpg"):
        st.image("perfil.jpg", caption="Ellen Kauane", use_container_width=True)
    else:
        st.image(
            "perfil.jpg",
            caption="Aluna",
            use_container_width=True
        )

st.divider()

st.header("Minha formação")

st.write("**Curso:** Técnico em Informática")
st.write("**Instituição de Ensino:** Instituto Federal Mato Grosso do Sul")
st.write("**Período atual:** 3º Ano - 6º Semestre")

st.write("**Disciplinas favoritas:**")
st.markdown("""
* Banco de Dados
* História
* Biologia
""")

st.divider()

st.header("Minhas habilidades")

col_hab, col_hob = st.columns(2)

with col_hab:
    st.subheader("Conhecimentos e Habilidades")
    st.markdown("""
    * Modelagem e organização de Banco de Dados
    * Desenvolvimento básico de páginas web 
    * Trabalho em equipe e comunicação (desenvolvidos tanto em projetos quanto no esporte)
    * Uso de ferramentas digitais
    """)

with col_hob:
    st.subheader("Hobbies e Atividades Favoritas")
    st.markdown("""
    * Jogar vôlei
    * Ouvir músicas
    * Jogar videogame
    """)

st.subheader("Relação com a área da Informática")
st.write(
    "Embora meus planos profissionais futuros não estejam voltados para seguir carreira na área de Informática, mas sim querer atuar na área da Saúde como fisioterapeuta, mas"
    "caso precisasse atuar nesse ramo, escolheria a área de **Banco de Dados**, "
    "pois é a disciplina técnica com a qual mais me identifico pela parte de organização e estruturação lógica."
)

st.divider()

st.header("Conheça o visitante")
st.write("Preencha os campos abaixo para se apresentar:")

nome_visitante = st.text_input("Digite o seu nome:")
idade_visitante = st.number_input("Informe a sua idade:", min_value=0, max_value=120, step=1)
curso_interesse = st.selectbox(
    "Selecione um curso de seu interesse:",
    ["Técnico em Informática", "Enfermagem / Saúde", "História / Ciências Humanas", "Administração", "Outro"]
)
mensagem_visitante = st.text_area("Deixe uma mensagem ou comentário:")

if st.button("Exibir informações"):
    if nome_visitante.strip() == "":
        st.warning("Por favor, digite o seu nome antes de exibir as informações.")
    else:
        st.success("Informações registradas com sucesso!")
        st.write(f"**Nome:** {nome_visitante}")
        st.write(f"**Idade:** {idade_visitante} anos")
        st.write(f"**Curso de interesse:** {curso_interesse}")
        st.write(f"**Mensagem:** {mensagem_visitante if mensagem_visitante else 'Nenhuma mensagem deixada.'}")
        
        if idade_visitante >= 18:
            st.info("Status: O visitante é **maior de idade**.")
        else:
            st.info("Status: O visitante é **menor de idade**.")

st.divider()



st.header("Calculadora")
st.write("Realize operações matemáticas básicas abaixo:")

col_num1, col_num2 = st.columns(2)

with col_num1:
    primeiro_numero = st.number_input("Digite o primeiro número:", value=0.0, format="%.2f")

with col_num2:
    segundo_numero = st.number_input("Digite o segundo número:", value=0.0, format="%.2f")

operacao = st.selectbox(
    "Escolha a operação matemática:",
    ["Adição (+)", "Subtração (-)", "Multiplicação (*)", "Divisão (/)"]
)

if st.button("Calcular"):
    if operacao == "Adição (+)":
        resultado = primeiro_numero + segundo_numero
        st.success(f"Resultado da adição: **{resultado:.2f}**")
        
    elif operacao == "Subtração (-)":
        resultado = primeiro_numero - segundo_numero
        st.success(f"Resultado da subtração: **{resultado:.2f}**")
        
    elif operacao == "Multiplicação (*)":
        resultado = primeiro_numero * segundo_numero
        st.success(f"Resultado da multiplicação: **{resultado:.2f}**")
        
    elif operacao == "Divisão (/)":
        if segundo_numero == 0:
            st.error("Erro: Não é possível dividir um número por zero!")
        else:
            resultado = primeiro_numero / segundo_numero
            st.success(f"Resultado da divisão: **{resultado:.2f}**")