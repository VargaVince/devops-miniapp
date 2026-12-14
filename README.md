# Bevásárlólista mini alkalmazás

## Funkció
A Flask alkalmazás lehetővé teszi elemek hozzáadását és a lista lekérését.

## Technológiák
- Python, Flask
- Git és GitHub
- GitHub Actions
- Render

## Futtatás helyben
1. Függőségek telepítése: `pip install -r requirements.txt`
2. Tesztek futtatása: `python -m unittest`
3. Alkalmazás indítása: `python app.py`

## CI/CD folyamat
A `main` ágra történő push elindítja a GitHub Actions tesztjeit.
A Render a GitHub-repository változásai alapján automatikusan deployol.

## Elérhetőségek
- GitHub repository: [https://github.com/VargaVince/devops-miniapp]
- Telepített alkalmazás: [https://devops-miniapp.onrender.com/]

## Korlátozások
Az elemek jelenleg memóriában tárolódnak, ezért az alkalmazás újraindításakor törlődnek.
