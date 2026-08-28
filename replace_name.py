import os
import re

def replace_in_files():
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = content.replace('OLANREWAJU SULAIMON', 'ADEWALE AKINOSUN')
                new_content = new_content.replace('Olanrewaju Sulaimon', 'Adewale Akinosun')
                new_content = new_content.replace('olanrewajusulaimon', 'adewaleakinosun')
                new_content = new_content.replace('OLANREWAJU-SULAIMON', 'ADEWALE-AKINOSUN')
                new_content = new_content.replace('OLANREWAJU-PICS.jpg', 'ADEWALE-PICS.webp')
                new_content = new_content.replace('OLANREWAJU', 'ADEWALE')
                new_content = new_content.replace('Olanrewaju', 'Adewale')
                
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)

if __name__ == '__main__':
    replace_in_files()
