import streamlit as st
import ollama
import PyPDF2

st.set_page_config(page_title='IA Analisadora de Editais', layout='centered')

st.title("Analisador de Editais Inteligente")
st.subheader("Portfólio de IA - Extração Automatica de dados")

pdf_file = st.file_uploader("Arraste o arquivo PDF para aqui", type=["pdf"])

if pdf_file:
    with st.spinner("Extraindo dados do pdf..."):
        reader = PyPDF2.PdfReader(pdf_file)
        texto_edital = ""
        for i in range(min(100, len(reader.pages))):
            texto_edital+=reader.pages[i].extract_text()
    st.success("Texto extraido com sucesso!")

prompt = f"""

Você é um especialista em licitações públicas brasileiras. 
    Analise o trecho do edital abaixo e extraia os seguintes pontos de forma estruturada:
    1. Objeto da Licitação (o que está sendo comprado/contratado)
    2. Modalidade (Pregão, Concorrência, etc.)
    3. Data e Horário da Sessão Pública
    4. Valor Global ou valor total estimado.
    5. Principais requisitos de habilitação técnica.
    6. Se há inversão de etapas ou não.
    7. Garantia de proposta.

    Responda em Markdown, use negrito para os títulos.

    Texto do Edital:
    {texto_edital[:15000]} 
    """
if st.button("Gerar resumo com IA"):
    with st.spinner("A IA esta analisando o edital..."):
        try:
            response = ollama.chat(
                model = 'llama3.2',
                messages = [{'role':'user', 'content':prompt}],
                options={'num_ctx':8192}
                )
            st.markdown("### Resumo Extruturado")
            st.write(response['message']['content'])
        except Exception as e:
            st.error(f"Erro ao conectar com o Ollama: {e}. Certifique-se que o Ollama está aberto!")




