# -*- coding: utf-8 -*-
"""
Download batches of CHEMBL molecues as SDF files. 
This program does so by reading chembl_ID_list.txt, which contains one CHEMBL ID per line
and saves the results into multiple SDF files. 

@author: Bin Jin
"""

import requests
import time

INPUT_FILE = "chembl_ID_list.txt"
BATCH_SIZE = 500   # Adjust batch size if needed
OUTPUT_PREFIX = "chembl_molecules"  # Example of output file: chembl_molecules_1.sdf


# Reads the CHEMBL IDs from the file and puts them into a list
def read_ids(filename):
    with open(filename) as f:
        return [line.strip() for line in f if line.strip()]


# Gets the SDFs for a batch of CHEMBL IDs.
def fetch_sdf(batch_ids):
    ids_str = ";".join(batch_ids)
    url = f"https://www.ebi.ac.uk/chembl/api/data/molecule/set/{ids_str}?format=sdf"
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.text


def main():
    ids = read_ids(INPUT_FILE)
    print(f"Loaded {len(ids)} CHEMBL IDs from {INPUT_FILE}")

    # For loop going from first to last ID, stepping in batch sizes (0, 500, 1000, etc.)
    for i in range(0, len(ids), BATCH_SIZE):
        batch = ids[i:i+BATCH_SIZE]
        print(f"Fetching batch {i//BATCH_SIZE + 1} ({len(batch)} IDs)...")

        try:
            sdf_data = fetch_sdf(batch)
        except Exception as e:
            print(f"Error fetching batch {i//BATCH_SIZE + 1}: {e}")

            # Allow the algorithm to wait 5 seconds before continuing onto the next loop
            time.sleep(5)
            continue

        output_file = f"{OUTPUT_PREFIX}_{i//BATCH_SIZE + 1}.sdf"
        with open(output_file, "w") as out_f:
            out_f.write(sdf_data)
        print(f"✅ Saved {output_file}")

        # Script waits a second before the next iteration
        time.sleep(1)


if __name__ == "__main__":
    main()