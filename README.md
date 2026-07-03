# transformacoes-geometricas-imagem
# Transformações Geométricas de Imagens com Homografia

Este projeto consiste numa ferramenta em Python desenvolvida para aplicar transformações geométricas e espaciais em imagens digitais utilizando matrizes de homografia ($3 \times 3$) e a biblioteca OpenCV. 

O script foi estruturado para ser executado em ambientes interativos como o **Google Colab**, possuindo rotinas de upload e download direto na interface.

## 🚀 Funcionalidades

O sistema oferece três operações principais baseadas em álgebra linear e matrizes de transformação:

1. **Endireitar Quadrilátero (Retificação de Perspetiva):**
   * Transforma qualquer região quadrilátera distorcida por perspetiva num retângulo perfeito.
   * **Modo Automático:** Utiliza o algoritmo de Canny para deteção de bordas e aproximação de contornos.
   * **Modo Manual:** Gera uma grade pixelada detalhada sobre a imagem original para que o utilizador selecione as coordenadas dos 4 cantos de forma precisa.

2. **Rotação Livre:**
   * Rotaciona a imagem em qualquer ângulo (positivo ou negativo).
   * Possui uma matriz de translação integrada que recalcula os novos cantos da imagem, evitando que as bordas sejam cortadas durante a rotação.

3. **Escala Espacial:**
   * Altera as dimensões da imagem de forma independente nos eixos horizontal ($X$) e vertical ($Y$) através de fatores multiplicadores.

## 🔢 Rigor Matemático

Para além do processamento visual, o script realiza análises matemáticas das transformações aplicadas:
* **Cálculo do Determinante:** Avalia a matriz de homografia $H$. Se $\det(H) \neq 0$, o sistema valida que a transformação é **bijetiva** (invertível).
* **Exibição de Matrizes:** Apresenta a matriz de transformação direta $H$ e a sua respetiva matriz inversa $H^{-1}$ formatadas no terminal.

## 🛠️ Tecnologias e Bibliotecas

* **Python 3**
* **OpenCV (`cv2`):** Processamento matemático e transformações de perspetiva (`warpPerspective`).
* **NumPy:** Manipulação de matrizes e cálculo de determinantes/inversas.
* **Matplotlib:** Renderização dos gráficos de referência e eixos de coordenadas.

## 💻 Como Executar

Por conter dependências específicas do ecossistema Google Colab (`from google.colab import files`), o código foi desenhado para correr preferencialmente em notebooks Jupyter na nuvem.

1. Copie o código do ficheiro `transformacoes.py`.
2. Cole numa célula do Google Colab.
3. Execute a célula, faça o upload da sua imagem e siga as instruções numéricas no terminal.
