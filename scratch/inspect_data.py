import json

with open('tone3000_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for tid in ['72085', '67714']:
    t = data[tid]
    print(f"=== Tone ID: {tid} | Title: {t.get('title')} ===")
    print(f"Autor (Użytkownik): {t.get('user', {}).get('username')}")
    print(f"Kategoria (Gear): {t.get('gear')}")
    print(f"Format: {t.get('format')} | Modele A2: {t.get('a2_models_count')} / Razem: {t.get('models_count')}")
    print(f"Pobrania: {t.get('downloads_count')} | Polubienia: {t.get('favorites_count')}")
    print(f"Data utworzenia: {t.get('created_at')}")
    print(f"Marki (Makes): {', '.join([m['name'] for m in t.get('makes', [])])}")
    print(f"Tagi: {', '.join([tag['name'] for tag in t.get('tags', [])])}")
    print(f"URL: {t.get('url')}")
    print(f"Opis:\n{t.get('description')}")
    print("=" * 60 + "\n")
