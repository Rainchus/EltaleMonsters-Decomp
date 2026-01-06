#!/usr/bin/env python3
"""
Preprocess assembly files after splat split.
Modifies 1050.s in-place to replace function names.
"""

import re
from pathlib import Path


def preprocess_asm_files():
    """
    Find and preprocess assembly files that need modifications.
    Currently handles asm/1050.s
    """
    # Path to the 1050.s file (adjust if your asm structure is different)
    asm_file = Path("asm/1050.s")
    
    if not asm_file.exists():
        print(f"Warning: {asm_file} not found, skipping preprocessing")
        return
    
    print(f"Preprocessing {asm_file}...")
    
    # Read the file
    with open(asm_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Track if we made any changes
    original_content = content
    
    # Replace func_801009EC with func_801009EC_ovl_title
    # Use word boundaries to ensure we only match the exact string
    content = re.sub(r'\bfunc_801009EC\b', 'func_801009EC_ovl_title', content)
    
    # Replace func_8020C11C with func_8020C11C_ovl_title_extra
    # Use word boundaries to ensure we only match the exact string
    content = re.sub(r'\bfunc_8020C11C\b', 'func_8020C11C_ovl_title_extra', content)

    # Replace func_8020C16C with func_8020C16C_ovl_intro
    # Use word boundaries to ensure we only match the exact string
    content = re.sub(r'\bfunc_8020C16C\b', 'func_8020C16C_ovl_intro', content)

    # Replace func_8020C15C with func_8020C15C_ovl_ending
    # Use word boundaries to ensure we only match the exact string
    content = re.sub(r'\bfunc_8020C15C\b', 'func_8020C15C_ovl_ending', content)
    
    # Write back only if changes were made
    if content != original_content:
        with open(asm_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Successfully preprocessed {asm_file}")
    else:
        print(f"No changes needed for {asm_file}")


if __name__ == '__main__':
    preprocess_asm_files()