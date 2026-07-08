import pandas as pd
import streamlit as st

# Passo 1: Carregar os dados do arquivo excel

tabela = pd.read_excel('NEW_ChamadosOdisFeedback.xlsx', sheet_name='Chamados')


# Passo 2: Organizar os dados necessários para a análise

tabela = tabela.drop(columns=['Responsável DA', 'Chamado\nConcluído por', 'Ticket aberto corretamente?']) # Este passo apaga as colunas desnecessárias para a análise 

tabela["Chamando\nEncaminhado \na VWAG?"] = tabela["Chamando\nEncaminhado \na VWAG?"].fillna("Não") # Este passo preenche os valores nulos da coluna "Chamando \nEncaminhado \na VWAG?" com "Não"

tabela["Chamado encaminhado ao Forum de Casos Críticos?"] = tabela["Chamado encaminhado ao Forum de Casos Críticos?"].fillna("Não") # Este passo preenche os valores nulos da coluna "Chamado encaminhado ao Forum de Casos Críticos?" com "Não"

tabela["Ticket procedente?"] = tabela["Ticket procedente?"].fillna("Não") # Este passo preenche os valores nulos da coluna "Ticket procedente?" com "Não"
tabela["Ticket procedente?"] = tabela["Ticket procedente?"].astype(str).str.strip()
print(tabela)

tabela["Motivo de abertura do ticket"] = tabela["Motivo de abertura do ticket"].fillna("Não informado") # Este passo preenche os valores nulos da coluna "Motivo de abertura do ticket" com "Não informado"
print(tabela)

quantidade_total_casos = (len(tabela['Núm. Chamado \nSalesForce'])) # Conta a quantidade total de linhas da tabela
print(quantidade_total_casos)

chamados_procedentes = tabela["Ticket procedente?"].value_counts() # Conta a quantidade de chamados procedentes e não procedentes
print(chamados_procedentes)

chamados_VWAG = tabela["Chamando\nEncaminhado \na VWAG?"].value_counts()
print(chamados_VWAG)

chamados_CFEC = tabela["Chamado encaminhado ao Forum de Casos Críticos?"].value_counts()
print(chamados_CFEC)


tabela["Tempo \nde\nResposta"] = pd.to_numeric(tabela["Tempo \nde\nResposta"],errors="coerce") # Converte a coluna "Tempo \nde\nResposta" para o tipo numérico, substituindo valores não numéricos por NaN
media_resposta = tabela["Tempo \nde\nResposta"].mean() # Calcula a média da coluna "Tempo \nde\nResposta"
media_resposta = round(media_resposta,2) # Arredonda a média para 2 casas decimais
print(media_resposta)

data_inicio = tabela["Data \nRecebimento"].dt.strftime("%Y-%m") # Obtém mês e ano "Data \nRecebimento"





# Passo 3: Configurar a interface do Streamlit

st.title("Análise de Chamados ODIS") # Define o título da página

# Filtrar os dados com base na seleção do usuário
data = st.select_slider("Selecione o período", options=sorted(data_inicio.unique()))
filtro_data = tabela[data_inicio == data]

quantidade_total_casos = len(filtro_data)

media_resposta = round(filtro_data["Tempo \nde\nResposta"].mean(),2)

qtde_procedentes = (filtro_data["Ticket procedente?"] == "Sim").sum()
qtde_nao_procedentes = (filtro_data["Ticket procedente?"] == "Não").sum()

qtde_VWAG = (filtro_data["Chamando\nEncaminhado \na VWAG?"] == "Sim").sum()
qtde_CFEC = (filtro_data["Chamado encaminhado ao Forum de Casos Críticos?"] == "Sim").sum()

motivos = (filtro_data["Motivo de abertura do ticket"].value_counts().sort_values(ascending=False).head(10))



# Passo 4: Preparar as visualizações dos dados


col1, col2 = st.columns(2) # Cria duas colunas para exibir os dados
with col1: st.metric(label="Quantidade total de casos", value=quantidade_total_casos)

with col2: st.metric(label="Tempo médio de resposta (dias)", value=round(media_resposta, 2))

col1, col2 = st.columns(2)
with col1: st.metric(label="Qtde. Tickets Procedentes", value=qtde_procedentes)
with col2: st.metric(label="Qtde. Tickets Não Procedentes", value=qtde_nao_procedentes)

col1, col2 = st.columns(2)
with col1: st.metric(label="Qtde. enviados a VWAG",value=qtde_VWAG)
with col2: st.metric(label="Qtde. enviado ao CFEC", value=qtde_CFEC)

st.bar_chart(motivos)



