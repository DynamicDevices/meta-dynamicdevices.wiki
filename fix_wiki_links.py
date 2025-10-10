#!/usr/bin/env python3
"""
GitHub Wiki Link Checker and Fixer
Ensures all internal wiki links use correct GitHub wiki format.

GitHub Wiki Link Rules:
1. [[Page-Name]] - Links to Page-Name.md
2. [[Page-Name|Display Text]] - Links to Page-Name.md with custom text
3. No relative paths (./file.md) - use wiki format instead
4. No file extensions in wiki links
5. Spaces in page names become dashes
"""

import os
import re
import sys
from pathlib import Path

def get_all_wiki_pages():
    """Get all .md files in the wiki directory (without .md extension)"""
    wiki_pages = set()
    for file in Path('.').glob('*.md'):
        if file.name != 'README.md':  # Exclude README
            wiki_pages.add(file.stem)
    return wiki_pages

def fix_wiki_links(content, filename):
    """Fix various link formats to proper GitHub wiki format"""
    changes = []
    
    # Get all available wiki pages for validation
    wiki_pages = get_all_wiki_pages()
    
    # Pattern 1: Fix relative markdown links like [text](./file.md) or [text](file.md)
    def fix_relative_links(match):
        text = match.group(1)
        path = match.group(2)
        
        # Extract filename without extension and path
        if path.startswith('./'):
            path = path[2:]
        if path.endswith('.md'):
            path = path[:-3]
        
        # Convert to wiki format
        page_name = path.replace(' ', '-')
        if page_name in wiki_pages:
            changes.append(f"Fixed relative link: [{text}]({match.group(2)}) → [[{page_name}|{text}]]")
            return f"[[{page_name}|{text}]]"
        else:
            changes.append(f"WARNING: Referenced page '{page_name}' not found in wiki")
            return match.group(0)  # Keep original if page doesn't exist
    
    content = re.sub(r'\[([^\]]+)\]\((\./[^)]+\.md|[^)]+\.md)\)', fix_relative_links, content)
    
    # Pattern 2: Fix directory-based wiki links like [[Hardware-Reference/Edge-EInk-Board]]
    def fix_directory_links(match):
        full_match = match.group(0)
        link_content = match.group(1)
        
        # Check if it has custom display text
        if '|' in link_content:
            page_path, display_text = link_content.split('|', 1)
        else:
            page_path = link_content
            display_text = None
        
        # Convert directory/file format to flattened format
        if '/' in page_path:
            # Convert path to flattened name
            flattened_name = page_path.replace('/', '-')
            
            if flattened_name in wiki_pages:
                if display_text:
                    new_link = f"[[{flattened_name}|{display_text}]]"
                else:
                    new_link = f"[[{flattened_name}]]"
                changes.append(f"Fixed directory link: {full_match} → {new_link}")
                return new_link
            else:
                changes.append(f"WARNING: Flattened page '{flattened_name}' not found for {full_match}")
        
        return full_match  # Keep original if no changes needed
    
    content = re.sub(r'\[\[([^\]]+)\]\]', fix_directory_links, content)
    
    # Pattern 3: Validate existing wiki links
    def validate_wiki_links(match):
        full_match = match.group(0)
        link_content = match.group(1)
        
        # Extract page name (before | if present)
        if '|' in link_content:
            page_name = link_content.split('|')[0]
        else:
            page_name = link_content
        
        if page_name not in wiki_pages:
            changes.append(f"WARNING: Wiki page '{page_name}' referenced in {full_match} does not exist")
        
        return full_match  # Don't change valid wiki links
    
    content = re.sub(r'\[\[([^\]]+)\]\]', validate_wiki_links, content)
    
    return content, changes

def check_file(filepath):
    """Check and fix links in a single file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            original_content = f.read()
        
        fixed_content, changes = fix_wiki_links(original_content, filepath)
        
        if changes:
            print(f"\n📄 {filepath}:")
            for change in changes:
                print(f"  • {change}")
            
            # Write fixed content back to file
            if fixed_content != original_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(fixed_content)
                print(f"  ✅ Fixed {len([c for c in changes if not c.startswith('WARNING')])} links")
            
            return len([c for c in changes if c.startswith('WARNING')])
        else:
            print(f"✅ {filepath}: All links OK")
            return 0
            
    except Exception as e:
        print(f"❌ Error processing {filepath}: {e}")
        return 1

def main():
    """Main function to check all markdown files"""
    print("🔗 GitHub Wiki Link Checker and Fixer")
    print("=" * 50)
    
    # Get all markdown files
    md_files = list(Path('.').glob('*.md'))
    if not md_files:
        print("No markdown files found in current directory")
        return 0
    
    print(f"Found {len(md_files)} markdown files")
    
    # Get available wiki pages
    wiki_pages = get_all_wiki_pages()
    print(f"Available wiki pages: {len(wiki_pages)}")
    
    warnings = 0
    for md_file in md_files:
        warnings += check_file(md_file)
    
    print("\n" + "=" * 50)
    if warnings > 0:
        print(f"⚠️  Completed with {warnings} warnings")
        print("Please check the warnings above and ensure referenced pages exist")
        return 1
    else:
        print("✅ All wiki links are properly formatted!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
