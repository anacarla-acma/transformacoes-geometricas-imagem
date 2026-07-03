import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
from google.colab import files
from IPython.display import HTML
import base64
import math

print("Upload da imagem:")
uploaded = files.upload()
nome = list(uploaded.keys())[0]
img = cv.imread(nome)
h, w = img.shape[:2]

# ============================================
# ESCOLHER A OPERAÇÃO
# ============================================
print("\n" + "="*50)
print("ESCOLHA A OPERAÇÃO")
print("="*50)
print("1 - Endireitar quadrilátero (transformar em retângulo)")
print("2 - Rotacionar a imagem (qualquer ângulo)")
print("3 - Escalar a imagem (aumentar ou diminuir)")

opcao = input("\nDigite 1, 2 ou 3: ")

# ============================================
# VARIÁVEIS
# ============================================
pontos = None
H = None
largura_saida = w
altura_saida = h

# ============================================
# OPÇÃO 1: ENDIREITAR QUADRILÁTERO
# ============================================
if opcao == "1":
    print("\n" + "="*50)
    print("ENDIREITAR QUADRILÁTERO")
    print("="*50)
    print("Escolha o modo de seleção dos pontos:")
    print("  1 - Detecção automática de bordas")
    print("  2 - Digitar coordenadas manualmente")

    modo = input("\nDigite 1 ou 2: ")

    if modo == "1":
        # Detecção automática
        print("\nDetectando bordas...")
        cinza = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
        blurred = cv.GaussianBlur(cinza, (5, 5), 0)
        bordas = cv.Canny(blurred, 50, 150)
        kernel = np.ones((3, 3), np.uint8)
        bordas_dilatadas = cv.dilate(bordas, kernel, iterations=2)
        contornos, _ = cv.findContours(bordas_dilatadas, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        area_minima = h * w * 0.01
        contornos_grandes = [c for c in contornos if cv.contourArea(c) > area_minima]

        if contornos_grandes:
            maior = max(contornos_grandes, key=cv.contourArea)
            perimetro = cv.arcLength(maior, True)
            aprox = cv.approxPolyDP(maior, 0.02 * perimetro, True)
            if len(aprox) != 4:
                rect = cv.minAreaRect(maior)
                aprox = cv.boxPoints(rect)
                aprox = np.int32(aprox)
            pontos = aprox.reshape(4, 2).astype(np.float32)
        else:
            pontos = np.array([[0,0], [w-1,0], [w-1,h-1], [0,h-1]], dtype=np.float32)

        print("\nPontos detectados:")
        for i, p in enumerate(pontos):
            print(f"  Ponto {i+1}: ({p[0]:.0f}, {p[1]:.0f})")

    else:
        # ============================================
        # MODO MANUAL: MOSTRAR IMAGEM COM GRADE
        # ============================================
        print("\n" + "="*50)
        print("MODO MANUAL - DIGITAR COORDENADAS")
        print("="*50)

        # Mostrar imagem com grade e valores numericos
        fig, ax = plt.subplots(figsize=(14, 9))
        img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
        ax.imshow(img_rgb)

        # Configurar eixos
        ax.set_xlim(0, w)
        ax.set_ylim(h, 0)
        ax.set_xlabel('EIXO X (pixels)', fontsize=12, fontweight='bold')
        ax.set_ylabel('EIXO Y (pixels)', fontsize=12, fontweight='bold')
        ax.set_title(f'IMAGEM PARA REFERÊNCIA - Dimensões: {w} x {h} pixels', fontsize=14, fontweight='bold')

        # Grid com valores numericos
        step_x = max(50, w // 10)
        step_y = max(50, h // 10)
        xticks = np.arange(0, w+1, step_x)
        yticks = np.arange(0, h+1, step_y)
        ax.set_xticks(xticks)
        ax.set_yticks(yticks)
        ax.set_xticklabels([f'{int(x)}' for x in xticks], rotation=45, fontsize=8)
        ax.set_yticklabels([f'{int(y)}' for y in yticks], fontsize=8)
        ax.grid(True, alpha=0.3, linestyle='--')

        # Destacar pontos importantes
        ax.plot(0, 0, 'go', markersize=8, label='Origem (0,0)')
        ax.plot(w-1, 0, 'bo', markersize=6, label=f'Canto ({w-1}, 0)')
        ax.plot(0, h-1, 'bo', markersize=6, label=f'Canto (0, {h-1})')
        ax.plot(w-1, h-1, 'bo', markersize=6, label=f'Canto ({w-1}, {h-1})')
        ax.plot(w//2, h//2, 'm*', markersize=12, label=f'Centro ({w//2}, {h//2})')

        # Mostrar coordenadas dos cantos na imagem
        ax.text(10, 20, f'(0,0)', color='cyan', fontsize=10,
                bbox=dict(boxstyle="round", facecolor='black', alpha=0.6))
        ax.text(w-80, 20, f'({w-1},0)', color='cyan', fontsize=10,
                bbox=dict(boxstyle="round", facecolor='black', alpha=0.6))
        ax.text(10, h-30, f'(0,{h-1})', color='cyan', fontsize=10,
                bbox=dict(boxstyle="round", facecolor='black', alpha=0.6))
        ax.text(w-100, h-30, f'({w-1},{h-1})', color='cyan', fontsize=10,
                bbox=dict(boxstyle="round", facecolor='black', alpha=0.6))

        ax.legend(loc='upper right', fontsize=9)
        plt.tight_layout()
        plt.show()

        # Informacoes para o usuario
        print("\n" + "="*50)
        print("📐 COORDENADAS DE REFERÊNCIA")
        print("="*50)
        print(f"LARGURA da imagem: {w} pixels (X varia de 0 a {w-1})")
        print(f"ALTURA da imagem: {h} pixels (Y varia de 0 a {h-1})")
        print(f"\nPontos de referência:")
        print(f"  • Origem (canto superior esquerdo): (0, 0)")
        print(f"  • Canto superior direito: ({w-1}, 0)")
        print(f"  • Canto inferior esquerdo: (0, {h-1})")
        print(f"  • Canto inferior direito: ({w-1}, {h-1})")
        print(f"  • Centro: ({w//2}, {h//2})")

        print("\n" + "="*50)
        print("DIGITE OS 4 PONTOS DO QUADRILÁTERO")
        print("="*50)
        print("Ordem dos pontos:")
        print("  Ponto 1: Superior Esquerdo")
        print("  Ponto 2: Superior Direito")
        print("  Ponto 3: Inferior Direito")
        print("  Ponto 4: Inferior Esquerdo")
        print("\n💡 Use os valores dos eixos na imagem como referência!\n")

        pontos = []
        for i in range(4):
            print(f"Ponto {i+1}:")
            while True:
                try:
                    x = int(input(f"  X (0 a {w-1}): "))
                    y = int(input(f"  Y (0 a {h-1}): "))
                    if 0 <= x < w and 0 <= y < h:
                        pontos.append([x, y])
                        print(f"  ✅ ({x}, {y}) registrado\n")
                        break
                    else:
                        print(f"  ❌ Coordenada fora da imagem! X: 0-{w-1}, Y: 0-{h-1}\n")
                except ValueError:
                    print("  ❌ Digite números inteiros!\n")

        pontos = np.array(pontos, dtype=np.float32)

        # Mostrar confirmacao com os pontos marcados
        fig2, ax2 = plt.subplots(figsize=(14, 9))
        ax2.imshow(img_rgb)
        ax2.set_title('CONFIRMAÇÃO - Pontos selecionados', fontsize=14, fontweight='bold')
        ax2.set_xlabel('X (pixels)')
        ax2.set_ylabel('Y (pixels)')
        ax2.grid(True, alpha=0.3)

        # Mostrar grade na confirmacao
        ax2.set_xticks(xticks)
        ax2.set_yticks(yticks)
        ax2.set_xticklabels([f'{int(x)}' for x in xticks], rotation=45, fontsize=8)
        ax2.set_yticklabels([f'{int(y)}' for y in yticks], fontsize=8)

        # Desenhar pontos e linhas
        for i in range(4):
            ax2.plot(pontos[i][0], pontos[i][1], 'ro', markersize=10)
            ax2.text(pontos[i][0], pontos[i][1], str(i+1), color='white', fontsize=14,
                     fontweight='bold', ha='center', va='center')
            ax2.text(pontos[i][0]+15, pontos[i][1]-15, f'({pontos[i][0]:.0f}, {pontos[i][1]:.0f})',
                     color='yellow', fontsize=9, bbox=dict(boxstyle="round", facecolor='black', alpha=0.7))

        for i in range(4):
            j = (i+1)%4
            ax2.plot([pontos[i][0], pontos[j][0]], [pontos[i][1], pontos[j][1]], 'r-', linewidth=2)

        plt.tight_layout()
        plt.show()

        confirmar = input("\nOs pontos estão corretos? (s/n): ")
        if confirmar.lower() != 's':
            print("❌ Processo cancelado. Execute novamente.")
            pontos = None

    if pontos is not None:
        # Ordenar pontos
        centro = np.mean(pontos, axis=0)
        angulos = np.arctan2(pontos[:, 1] - centro[1], pontos[:, 0] - centro[0])
        indices = np.argsort(angulos)
        pontos = pontos[indices]
        soma = pontos[:, 0] + pontos[:, 1]
        idx_menor = np.argmin(soma)
        pontos = np.roll(pontos, -idx_menor, axis=0)

        print("\n" + "="*50)
        print("PONTOS UTILIZADOS NA TRANSFORMAÇÃO")
        print("="*50)
        for i, p in enumerate(pontos):
            print(f"Ponto {i+1}: ({p[0]:.0f}, {p[1]:.0f})")

        # Calcular retângulo de saída
        largura1 = np.linalg.norm(pontos[1] - pontos[0])
        largura2 = np.linalg.norm(pontos[2] - pontos[3])
        altura1 = np.linalg.norm(pontos[3] - pontos[0])
        altura2 = np.linalg.norm(pontos[2] - pontos[1])
        largura_saida = int(max(largura1, largura2))
        altura_saida = int(max(altura1, altura2))

        destino = np.array([[0,0], [largura_saida-1,0], [largura_saida-1,altura_saida-1], [0,altura_saida-1]], dtype=np.float32)

        print("\n" + "="*50)
        print("PONTOS DE DESTINO (RETÂNGULO PERFEITO)")
        print("="*50)
        for i, p in enumerate(destino):
            print(f"Destino {i+1}: ({p[0]:.0f}, {p[1]:.0f})")

        pts_origem = pontos.reshape(-1,1,2)
        pts_destino = destino.reshape(-1,1,2)
        H, _ = cv.findHomography(pts_origem, pts_destino, cv.RANSAC, 5.0)

        print(f"\n✅ Retângulo de saída: {largura_saida} x {altura_saida}")

# ============================================
# OPÇÃO 2: ROTACIONAR
# ============================================
elif opcao == "2":
    print("\n" + "="*50)
    print("ROTACIONAR IMAGEM")
    print("="*50)

    angulo = float(input("\nDigite o ângulo de rotação (graus): "))
    print("   Exemplos: 90 = 90° direita, -45 = 45° esquerda, 180 = inverter")

    angulo_rad = math.radians(angulo)
    cx = w / 2
    cy = h / 2

    H = np.array([
        [math.cos(angulo_rad), -math.sin(angulo_rad), cx*(1-math.cos(angulo_rad)) + cy*math.sin(angulo_rad)],
        [math.sin(angulo_rad),  math.cos(angulo_rad), cy*(1-math.cos(angulo_rad)) - cx*math.sin(angulo_rad)],
        [0, 0, 1]
    ], dtype=np.float32)

    cantos = np.array([[0,0], [w,0], [w,h], [0,h]], dtype=np.float32).reshape(-1,1,2)
    cantos_transformados = cv.perspectiveTransform(cantos, H)

    largura_saida = int(np.ceil(max(cantos_transformados[:,0,0]) - min(cantos_transformados[:,0,0])))
    altura_saida = int(np.ceil(max(cantos_transformados[:,0,1]) - min(cantos_transformados[:,0,1])))

    tx = -min(cantos_transformados[:,0,0])
    ty = -min(cantos_transformados[:,0,1])
    H_translacao = np.array([[1,0,tx],[0,1,ty],[0,0,1]], dtype=np.float32)
    H = H_translacao @ H

    print(f"✅ Rotação de {angulo}°")
    print(f"   Novo tamanho: {largura_saida} x {altura_saida}")

# ============================================
# OPÇÃO 3: ESCALAR
# ============================================
elif opcao == "3":
    print("\n" + "="*50)
    print("ESCALAR IMAGEM")
    print("="*50)

    escala_x = float(input("\nFator de escala em X (horizontal): "))
    escala_y = float(input("Fator de escala em Y (vertical): "))
    print("   Exemplos: 2.0 = dobra, 0.5 = metade")

    H = np.array([
        [escala_x, 0, 0],
        [0, escala_y, 0],
        [0, 0, 1]
    ], dtype=np.float32)

    largura_saida = int(w * escala_x)
    altura_saida = int(h * escala_y)

    print(f"✅ Escala: X{escala_x} x Y{escala_y}")
    print(f"   Original: {w} x {h}")
    print(f"   Novo tamanho: {largura_saida} x {altura_saida}")

# ============================================
# APLICAR TRANSFORMAÇÃO (se H existe)
# ============================================
if H is not None:
    resultado = cv.warpPerspective(img, H, (largura_saida, altura_saida), flags=cv.INTER_LINEAR)

    # Verificar bijeção
    det = np.linalg.det(H)
    print(f"\n🔢 Determinante de H: {det:.6f}")
    if abs(det) > 0.001:
        print("✅ H é INVERTÍVEL → TRANSFORMAÇÃO BIJETIVA")
    else:
        print("❌ Determinante próximo de zero → NÃO é bijetiva")

    H_inv = np.linalg.inv(H)

    # Mostrar matrizes
    print("\n" + "="*60)
    print("📐 MATRIZ H (Homografia)")
    print("="*60)
    print("┌" + "─"*52 + "┐")
    for i in range(3):
        print(f"│ {H[i,0]:12.6f} {H[i,1]:12.6f} {H[i,2]:12.6f} │")
    print("└" + "─"*52 + "┘")

    print("\n" + "="*60)
    print("📐 MATRIZ H⁻¹ (Inversa)")
    print("="*60)
    print("┌" + "─"*52 + "┐")
    for i in range(3):
        print(f"│ {H_inv[i,0]:12.6f} {H_inv[i,1]:12.6f} {H_inv[i,2]:12.6f} │")
    print("└" + "─"*52 + "┘")

    # Mostrar resultados
    fig, axes = plt.subplots(1, 2, figsize=(15, 7))

    img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    axes[0].imshow(img_rgb)
    if opcao == "1" and pontos is not None:
        for i in range(4):
            j = (i+1)%4
            axes[0].plot([pontos[i][0], pontos[j][0]], [pontos[i][1], pontos[j][1]], 'r-', linewidth=2)
            axes[0].plot(pontos[i][0], pontos[i][1], 'ro', markersize=8)
            axes[0].text(pontos[i][0], pontos[i][1], str(i+1), color='white', fontsize=12, fontweight='bold')
    axes[0].set_title(f'ORIGINAL\n{w} x {h}', fontsize=12)
    axes[0].axis('off')

    img_res_rgb = cv.cvtColor(resultado, cv.COLOR_BGR2RGB)
    axes[1].imshow(img_res_rgb)
    if opcao == "1":
        titulo = f'ENDIREITADA\n{largura_saida} x {altura_saida}'
    elif opcao == "2":
        titulo = f'ROTACIONADA\n{angulo}° - {largura_saida} x {altura_saida}'
    else:
        titulo = f'ESCALADA\nX{escala_x} x Y{escala_y} - {largura_saida} x {altura_saida}'
    axes[1].set_title(titulo, fontsize=12)
    axes[1].axis('off')

    plt.tight_layout()
    plt.show()

    # Salvar
    cv.imwrite("imagem_transformada.jpg", resultado)

    with open("imagem_transformada.jpg", "rb") as f:
        data = base64.b64encode(f.read()).decode()
    display(HTML(f'<a href="data:file/jpg;base64,{data}" download="imagem_transformada.jpg">📥 CLIQUE AQUI PARA BAIXAR A IMAGEM</a>'))

    print("\n" + "="*60)
    print("RESUMO FINAL")
    print("="*60)
    if opcao == "1":
        print(f"Operação: Endireitar quadrilátero")
        if pontos is not None:
            print(f"Pontos utilizados:")
            for i, p in enumerate(pontos):
                print(f"  Ponto {i+1}: ({p[0]:.0f}, {p[1]:.0f})")
    elif opcao == "2":
        print(f"Operação: Rotação de {angulo}°")
    else:
        print(f"Operação: Escala X{escala_x} x Y{escala_y}")
    print(f"Original: {w} x {h}")
    print(f"Resultado: {largura_saida} x {altura_saida}")
    print(f"Determinante: {det:.6f} → {'BIJETIVA' if abs(det) > 0.001 else 'NÃO BIJETIVA'}")
