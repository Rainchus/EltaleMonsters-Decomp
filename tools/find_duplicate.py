#!/usr/bin/env python3
"""
Find duplicate symbols in a symbol list file.
Reads address-symbol pairs and reports any duplicate symbol names.
"""

import sys
from collections import defaultdict
from pathlib import Path


def find_duplicate_symbols(filepath):
    """
    Parse symbol file and find duplicate symbol names.
    
    Args:
        filepath: Path to the symbol file
        
    Returns:
        dict: Dictionary mapping duplicate symbols to their addresses
    """
    symbol_addresses = defaultdict(list)
    
    with open(filepath, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            
            # Skip empty lines
            if not line:
                continue
            
            # Parse address and symbol
            parts = line.split()
            if len(parts) != 2:
                print(f"Warning: Skipping malformed line {line_num}: {line}")
                continue
            
            address, symbol = parts
            symbol_addresses[symbol].append(address)
    
    # Filter to only duplicates
    duplicates = {
        symbol: addresses 
        for symbol, addresses in symbol_addresses.items() 
        if len(addresses) > 1
    }
    
    return duplicates


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 find_duplicate_symbols.py <symbol_file>")
        print("Example: python3 find_duplicate_symbols.py undefined_syms.txt")
        sys.exit(1)
    
    filepath = Path(sys.argv[1])
    
    if not filepath.exists():
        print(f"Error: File '{filepath}' not found")
        sys.exit(1)
    
    duplicates = find_duplicate_symbols(filepath)
    
    if not duplicates:
        print("No duplicate symbols found!")
        return
    
    print(f"Found {len(duplicates)} duplicate symbol(s):\n")
    
    for symbol in sorted(duplicates.keys()):
        addresses = duplicates[symbol]
        print(f"Symbol: {symbol}")
        for addr in sorted(addresses):
            print(f"  - {addr}")
        print()


if __name__ == '__main__':
    main()