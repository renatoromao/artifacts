"""Copilot Studio success criteria (preview) - Instagram Option 2 brand carousel (PT)."""
import sys
sys.path.insert(0, "/home/claude/artifacts/scripts")
from brand_lib import slide
from PIL import Image
C = "/home/claude/vid/crops/"
OUT = "/home/claude/artifacts/instagram/2026-11-30-copilot-studio-success-criteria/"
im = lambda k: Image.open(C + k + ".png").convert("RGB")
S = [
 ("Agora o Copilot Studio *dá nota* para o seu agente.", im("criteria_tight"), "Success criteria (preview)",
  "Você escreve o que é um bom resultado e a IA *confere cada execução.*"),
 ("Workflow sem erro não é *agente certo.*", im("failed"), "1ª execução: Failed",
  "2 critérios passaram e 1 falhou, *mesmo com o workflow rodando sem erro.*"),
 ("E ele *explica o porquê.*", im("reason"), "Passed · Failed · Not measurable",
  "A resposta tinha cerca de 7 linhas para um limite de 4. *Ajustei as instruções.*"),
 ("Depois do ajuste: *3 de 3.*", im("passed"), "Nova execução: Passed",
  "Dica: “quatro linhas ou menos” funciona. *“Conciso” não.*"),
 ("A taxa de acerto fica no *Monitor.*", im("monitor2"), "Comenta CRITERIOS que eu te mando o link",
  "Qual critério você daria ao seu agente? Me siga para aprender sobre *Copilot e agentes de IA.*"),
]
for i, (t, img, p, b) in enumerate(S, 1):
    slide(i, len(S), t, img, p, b, title_size=88, img_h=500, path=f"{OUT}slide{i}.jpg")
print("ok")
