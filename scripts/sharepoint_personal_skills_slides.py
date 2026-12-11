"""Copilot in SharePoint personal skills - Instagram Option 2 brand carousel (PT)."""
import sys, os
sys.path.insert(0, "/home/claude/artifacts/scripts")
from brand_lib import slide
from PIL import Image
C = "/home/claude/sp/"
OUT = "/home/claude/artifacts/instagram/2026-12-11-sharepoint-personal-skills/"
os.makedirs(OUT, exist_ok=True)
im = lambda k: Image.open(C + k + ".png").convert("RGB")
S = [
 ("Sua skill no SharePoint agora *viaja com você.*", im("using_skill"), "Personal skills: Launched",
  "Você cria uma vez, em linguagem natural, e usa *em todos os sites.*"),
 ("Você pede. O Copilot *escreve a skill.*", im("draft"), "Create skill (built-in)",
  "Ele propõe nome, descrição e passos. *Você revisa antes de salvar.*"),
 ("Pessoal ou do site: *quem é o dono?*", im("table"), "Personal skill × Site skill",
  "A pessoal fica no seu OneDrive. A do site fica na biblioteca *Agent Assets.*"),
 ("Portabilidade *não dá acesso.*", im("results"), "Só o que você já pode acessar",
  "Skills não conectam a sistemas externos nem *executam código próprio.*"),
 ("E chegaram os *plugins.*", im("plugin"), "Comenta SKILLS que eu te mando o link",
  "Qual skill você salvaria? Me siga para aprender sobre *Copilot e agentes de IA.*"),
]
for i, (t, img, p, b) in enumerate(S, 1):
    slide(i, len(S), t, img, p, b, title_size=88, img_h=500, path=f"{OUT}slide{i}.jpg")
print("ok")
