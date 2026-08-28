import os

def fix_sulaimon():
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = content.replace('SULAIMON', 'AKINOSUN')
                new_content = new_content.replace('Sulaimon', 'Akinosun')
                new_content = new_content.replace('sulaimon', 'akinosun')
                
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)

if __name__ == '__main__':
    fix_sulaimon()
