import pandas as pd
import requests
import re
import time

INPUT_FILE = "Potential lipid biomarkers HMDBI ID.xlsx"
OUTPUT_FILE = "Potential lipid biomarkers HMBDI ID_filled.xlsx"

def extract_pubchem_cid(cell):
    """grab the PubChem CID from a cell that looks like '12345678(PubChem)'"""
    if pd.isna(cell):
        return None
    match = re.search(r"(\d+)[ ]*\(PubChem\)", str(cell))
    if match:
        return match.group(1)
    # if it's just a number, use that
    match = re.match(r"^(\d+)$", str(cell).strip())
    if match:
        return match.group(1)
    return None

def get_hmdb_from_pubchem(cid):
    """look up the PubChem CID to see if there's an HMDB ID linked to it"""
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/xrefs/RegistryID/JSON"
    try:
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            ids = data.get('InformationList', {}).get('Information', [{}])[0].get('RegistryID', [])
            for regid in ids:
                if regid.startswith('HMDB'):
                    return regid
    except Exception as e:
        print(f"Error fetching for CID {cid}: {e}")
    return None

def main():
    df = pd.read_excel(INPUT_FILE)
    # clean up the column names
    df.columns = [col.strip() for col in df.columns]
    # find the right columns to work with
    hmdb_col = [col for col in df.columns if 'hmdb' in col.lower()][0]
    pubchem_col = [col for col in df.columns if 'pubchem' in col.lower()][0]
    # fill in any missing HMDB IDs
    for idx, row in df.iterrows():
        hmdb = str(row[hmdb_col]).strip()
        if hmdb == '' or hmdb.lower() == 'n/a' or hmdb.lower() == 'na' or hmdb.lower() == 'nan':
            cid = extract_pubchem_cid(row[pubchem_col])
            if cid:
                hmdb_id = get_hmdb_from_pubchem(cid)
                if hmdb_id:
                    print(f"Row {idx}: Found HMDB {hmdb_id} for CID {cid}")
                    df.at[idx, hmdb_col] = hmdb_id
                else:
                    print(f"Row {idx}: No HMDB found for CID {cid}")
            else:
                print(f"Row {idx}: No valid PubChem CID")
            time.sleep(0.2)  # be nice to PubChem's servers
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"Saved updated file: {OUTPUT_FILE}")

if __name__ == "__main__":
    main() 