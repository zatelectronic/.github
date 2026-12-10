# Aplicar o super README da organização (zatelectronic/.github)

1. Extraia este .zip.
2. Copie as pastas `profile/`, `tools/` e `logos/` para dentro de
   `C:\Users\user\OneDrive\DOC\DEV\GitHub\.github\` (substituindo os arquivos).
3. No PowerShell:

```powershell
cd "C:\Users\user\OneDrive\DOC\DEV\GitHub\.github"

# remove arquivos da versão anterior que não são mais usados
git rm -q --ignore-unmatch profile/assets/*-escuro.svg profile/assets/logo-clara.png profile/assets/logo-escura.png profile/assets/simbolo.png .github/workflows/snake.yml

git add -A
git commit -m "Super README animado da organização (Paleta Oficial ZAT)"
git push
```

Para mudar textos ou cores: edite `tools/gerar_svgs.py` e rode `python tools/gerar_svgs.py org`.
