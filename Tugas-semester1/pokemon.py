import requests  

def ambil_daftar_pokemon():
    url = "https://pokeapi.co/api/v2/pokemon?limit=20"

    respon = requests.get(url).json()

    return respon["results"]

def ambil_detail_pokemon(nomor):
    url = f"https://pokeapi.co/api/v2/pokemon/{nomor}"
    respon = requests.get(url).json()
    return respon

def main():
    print("=== PROGRAM DATA POKEMON ===\n")
    daftar = ambil_daftar_pokemon()
    print("DAFTAR POKEMON:")
    for i, pokemon in enumerate(daftar, start=1):
        print(f"{i}. {pokemon['name']}")

    pilihan = int(input("\nMasukkan nomor Pokémon: "))

   
    detail = ambil_detail_pokemon(pilihan)

    print("\n==============================")
    print("DETAIL POKEMON")
    print("==============================")
    print(f"Nama   : {detail['name']}")
    print(f"Tinggi : {detail['height']}")
    print(f"Berat  : {detail['weight']}")
    print("Kemampuan:")
    for ability in detail["abilities"]:
        print(f"- {ability['ability']['name']}")

if __name__ == "__main__":
    main()
