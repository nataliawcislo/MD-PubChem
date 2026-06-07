# data_download.py
import requests
import json
import os

def download_pubchem(cid, save_dir="data"):
    """
    Pobiera dane molekuły z PubChem w formacie JSON.
    cid: PubChem Compound ID (np. 2244 = Aspirin)
    """
    os.makedirs(save_dir, exist_ok=True)
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/JSON"
    r = requests.get(url)
    if r.status_code != 200:
        raise ValueError(f"Nie udało się pobrać danych dla CID {cid}")
    
    data = r.json()
    filename = os.path.join(save_dir, f"{cid}.json")
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Dane zapisane: {filename}")
    return filename

if __name__ == "__main__":
    cid = 2244  # Aspirin jako przykład
    download_pubchem(cid)