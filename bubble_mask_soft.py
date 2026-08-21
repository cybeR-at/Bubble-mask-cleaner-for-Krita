from krita import *

def clear_bubbles():
    app = Krita.instance()
    doc = app.activeDocument()

    if not doc or not doc.selection():
        print("No active selection.")
        return

    selecao = doc.selection()
    
    # The exact math from your successful test
    grow_factor = 15
    selecao.grow(grow_factor, grow_factor)
    
    shrink_factor = 22
    selecao.shrink(shrink_factor, shrink_factor, False)
    
    doc.setSelection(selecao)

    root = doc.rootNode()
    nova_camada = doc.createNode("Clean Bubbles", "paintlayer")
    root.addChildNode(nova_camada, doc.activeNode())
    doc.setActiveNode(nova_camada)

    doc.waitForDone()

    fill_action = app.action("fill_selection_background_color")
    if fill_action:
        fill_action.trigger()
    else:
        fallback = app.action("fill_selection_foreground_color")
        if fallback:
            fallback.trigger()

    doc.waitForDone()

    # Throws away the "plastic sheet" so you can paint freely with your brush
    doc.setSelection(None)
    doc.refreshProjection()

clear_bubbles()