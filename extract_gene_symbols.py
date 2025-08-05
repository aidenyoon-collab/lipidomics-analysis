import re

gene_symbols = []

# read through the gene results file
with open('gene_result.txt', 'r') as infile:
    for line in infile:
        # look for lines like "1. NOD2" and grab the gene name
        match = re.match(r'^\d+\.\s+(\w+)', line)
        if match:
            gene_symbols.append(match.group(1))
        else:
            # also check for "Official Symbol: XYZ" format just in case
            match2 = re.search(r'Official Symbol:\s*(\w+)', line)
            if match2:
                gene_symbols.append(match2.group(1))

# remove duplicates but keep the order
gene_symbols = list(dict.fromkeys(gene_symbols))

# save the gene symbols to a csv file
with open('gene_symbols.csv', 'w') as outfile:
    outfile.write('GeneSymbol\n')
    for symbol in gene_symbols:
        outfile.write(symbol + '\n')

print(f"Extracted {len(gene_symbols)} gene symbols and saved to gene_symbols.csv") 