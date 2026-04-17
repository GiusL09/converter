#!/usr/bin/env python3
"""
Convertisseur PDF → DOCX Optimisé
Cible : Meilleure gestion des images flottantes et des bannières (Lions Club).
"""

import os
from pathlib import Path
from pdf2docx import Converter

def convert(pdf_path: str, docx_path: str | None = None) -> str:
    """
    Convertit un PDF en DOCX en essayant d'éviter les superpositions d'images.
    """
    pdf_path = Path(pdf_path).resolve()
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"Le fichier suivant n'existe pas : {pdf_path}")

    if docx_path is None:
        docx_path = pdf_path.with_suffix(".docx")
    else:
        docx_path = Path(docx_path).resolve()

    print(f"--- Début de la conversion ---")
    print(f"Source : {pdf_path.name}")

    try:
        cv = Converter(str(pdf_path))
        
        # PARAMÈTRES CRITIQUES POUR TON CAS :
        # - layout_optimize=True : tente de regrouper les blocs de manière logique.
        # - force_header=True : traite les logos du haut comme une zone à part.
        cv.convert(
            str(docx_path), 
            start=0, 
            end=None, 
            layout_optimize=True,
            force_header=True
        )
        
        cv.close()
        print(f"✅ Conversion réussie : {docx_path.name}")
        return str(docx_path)

    except Exception as e:
        print(f"❌ Erreur technique : {e}")
        raise e

if __name__ == "__main__":
    # Permet de tester le script seul en ligne de commande si besoin
    import sys
    if len(sys.argv) > 1:
        convert(sys.argv)