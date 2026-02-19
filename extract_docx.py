import zipfile
import xml.etree.ElementTree as ET
import sys
import os

docx_path = sys.argv[1]
output_path = "extracted_text.txt"

if not os.path.exists(docx_path):
    print(f"Error: File not found at {docx_path}")
    sys.exit(1)

try:
    with zipfile.ZipFile(docx_path) as z:
        xml_content = z.read('word/document.xml')
    
    tree = ET.fromstring(xml_content)
    
    text_content = []
    # Iterate over all elements
    for elem in tree.iter():
        # Check if it's a text node (ignoring namespace but checking tag name)
        if elem.tag.endswith('}t'):
            if elem.text:
                text_content.append(elem.text)
            else:
                text_content.append(' ') # Empty text node might act as spacer
        elif elem.tag.endswith('}br') or elem.tag.endswith('}cr'):
            text_content.append('\n')
        elif elem.tag.endswith('}p'):
            text_content.append('\n\n') # Paragraph break
            
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(''.join(text_content))
        
    print(f"Text extracted to {output_path}")

except Exception as e:
    print(f"Error: {e}")
