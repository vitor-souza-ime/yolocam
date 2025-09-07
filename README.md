# YOLOCam - Detecção de Objetos em Tempo Real com YOLO11

Este repositório contém um script em Python para **detecção de objetos em tempo real** utilizando a versão mais recente do algoritmo **YOLO11**, capturando vídeo da webcam e exibindo as caixas delimitadoras dos objetos detectados.

---

## Repositório

[https://github.com/vitor-souza-ime/yolocam](https://github.com/vitor-souza-ime/yolocam)

---

## Arquivos

- **main.py**: Script principal que abre a webcam, realiza a detecção de objetos com YOLO11 e permite salvar imagens com as marcações.

---

## Pré-requisitos

Antes de executar, instale as dependências necessárias:

```bash
pip install ultralytics opencv-python torch
````

> Certifique-se de ter Python 3.8+ instalado.

---

## Como executar

No terminal, dentro da pasta do projeto:

```bash
python main.py
```

O script abrirá a câmera e exibirá a janela com a detecção em tempo real.

**Controles:**

* Pressione **'g'** para salvar a foto com as caixas de detecção.
* Pressione **'q'** para sair do programa.

---

## Sobre YOLO11

YOLO11 (You Only Look Once) é uma das arquiteturas mais avançadas para **detecção de objetos em tempo real**, oferecendo:

* Alta precisão
* Baixa latência
* Capacidade de detectar múltiplos objetos em diferentes classes

No script, você pode trocar o modelo YOLO11 carregado para outras versões:

* `yolo11n.pt` → nano (mais leve e rápido)
* `yolo11s.pt` → small
* `yolo11m.pt` → medium
* `yolo11l.pt` → large
* `yolo11x.pt` → extra large (maior precisão, mais pesado)

---

## Licença

Este projeto está licenciado sob a licença MIT.


