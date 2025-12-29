import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuração visual
sns.set_theme(style="whitegrid")

def carregar_dados(caminho):
    """Carrega o CSV e aplica limpeza técnica."""
    print("🔄 Carregando dados...")
    try:
        df = pd.read_csv(caminho)
        
        # 1. Limpeza de colunas inúteis
        cols_drop = ['ERRO', 'Unnamed: 0']
        df = df.drop(columns=[c for c in cols_drop if c in df.columns])

        # 2. Renomear colunas ofuscadas
        df = df.rename(columns={'Dl@ d@ &en@n@': 'dia_da_semana'})

        # 3. Conversão de Datas
        df['Date of Incident'] = pd.to_datetime(df['Date of Incident'], errors='coerce')
        df['ano'] = df['Date of Incident'].dt.year
        df['mes_ano'] = df['Date of Incident'].dt.to_period('M')

        # 4. Tratamento de colunas numéricas (str -> int)
        cols_num = ['vitimas menor que 18', 'vitimas maiores que 18', 
                    'infratores menores que 18', 'infratores maiores que 18']
        for col in cols_num:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

        print(f"✅ Sucesso! {len(df)} registros carregados.")
        return df
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
        return None

def menu_visualizacao(df):
    while True:
        print("\n--- 📊 MENU DE VISUALIZAÇÃO ---")
        print("1. Top 5 Crimes (Barras)")
        print("2. Crimes por Ano (Barras)")
        print("3. Dias da Semana (Pizza)")
        print("4. Evolução Temporal (Linha)")
        print("5. Mapa de Calor (Correlação)")
        print("0. Voltar")
        
        opt = input(">> ")
        
        if opt == '1':
            top = df['transgrecao'].value_counts().head(5)
            plt.figure(figsize=(10,6))
            sns.barplot(x=top.values, y=top.index, palette='viridis')
            plt.title('Top 5 Crimes')
            plt.show()
            
        elif opt == '2':
            df['ano'].value_counts().sort_index().plot(kind='bar', color='skyblue')
            plt.title('Crimes por Ano')
            plt.show()
            
        elif opt == '3':
            df['dia_da_semana'].value_counts().plot(kind='pie', autopct='%1.1f%%')
            plt.ylabel('')
            plt.show()
            
        elif opt == '4':
            tipo = input("Digite o crime (ex: Robbery): ")
            dados = df[df['transgrecao'] == tipo].groupby('mes_ano').size()
            if not dados.empty:
                dados.index = dados.index.astype(str)
                dados.plot(kind='line', marker='o', color='red')
                plt.xticks(rotation=45)
                plt.show()
            else:
                print("⚠️ Nenhum registro encontrado.")
                
        elif opt == '5':
            corr = df.select_dtypes(include='number').corr()
            plt.figure(figsize=(8,6))
            sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
            plt.show()
            
        elif opt == '0':
            break

def menu_analise(df):
    while True:
        print("\n--- 🔍 MENU DE ANÁLISE ---")
        print("1. Filtrar por Ano")
        print("2. Estatística: Menores vs Maiores Infratores")
        print("3. Exportar CSV Filtrado")
        print("0. Voltar")
        
        opt = input(">> ")
        
        if opt == '1':
            ano = int(input("Ano: "))
            print(df[df['ano'] == ano]['transgrecao'].value_counts().head())
            
        elif opt == '2':
            menores = df['infratores menores que 18'].sum()
            maiores = df['infratores maiores que 18'].sum()
            print(f"Infratores Menores: {menores} | Maiores: {maiores}")
            
        elif opt == '3':
            arquivo = input("Nome do arquivo (ex: filtro.csv): ")
            df.to_csv(arquivo, index=False)
            print("✅ Arquivo salvo.")
            
        elif opt == '0':
            break

def main():
    arquivo = 'Crimes_2017-2025.csv'
    if not os.path.exists(arquivo):
        print(f"⚠️ Arquivo {arquivo} não encontrado na pasta!")
        return

    df = carregar_dados(arquivo)
    if df is None: return

    while True:
        print("\n=== 👮 EXPLORADOR DE CRIMES ===")
        print("1. Visualizações Gráficas")
        print("2. Análises de Dados")
        print("0. Sair")
        
        opcao = input("Escolha: ")
        
        if opcao == '1': menu_visualizacao(df)
        elif opcao == '2': menu_analise(df)
        elif opcao == '0': break

if __name__ == "__main__":
    main()