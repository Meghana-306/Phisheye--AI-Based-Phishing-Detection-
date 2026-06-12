html = open('api/index.html', 'r', encoding='utf-8', errors='ignore').read()

# Fix the broken line
old = """    return '<div class="h-item ' + (p?'phishing':'safe') + '" onclick="document.getElementById('urlInput').value='' + h.url.replace(/'/g,"\'") + ''">' +"""

new = """    return '<div class="h-item ' + (p?'phishing':'safe') + '" onclick="document.getElementById(\\'urlInput\\').value=\\''+h.url.replace(/\\'/g,\"\\\\'\")+'\\'">'+"""

html = html.replace(old, new)

with open('api/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Fixed! Length:", len(html))