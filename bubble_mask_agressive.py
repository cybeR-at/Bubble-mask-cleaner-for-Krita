from krita import *

def clear_bubbles():
    app = Krita.instance()
    doc = app.activeDocument()

    if not doc or not doc.selection():
        print("Nenhuma seleção ativa.")
        return

    selecao = doc.selection()
    
    # 1. Engole o texto: Expande o suficiente para fechar os buracos das letras
    selecao.grow(15, 15)
    
    # 2. Retrai a borda externa: Volta ao tamanho original + 2 pixels de segurança 
    # para não pintar por cima da linha preta do balão
    selecao.shrink(17, 17, False)
    
    doc.setSelection(selecao)

    # 3. Cria a camada branca
    root = doc.rootNode()
    nova_camada = doc.createNode("Clean Bubbles", "paintlayer")
    root.addChildNode(nova_camada, doc.activeNode())
    doc.setActiveNode(nova_camada)

    doc.waitForDone()

    # 4. Preenchimento de cor
    fill_action = app.action("fill_selection_background_color")
    if fill_action:
        fill_action.trigger()
    else:
        fallback = app.action("fill_selection_foreground_color")
        if fallback:
            fallback.trigger()

    doc.waitForDone()

    # 5. Limpa a seleção para digitar
    doc.setSelection(None)
    doc.refreshProjection()

clear_bubbles()
