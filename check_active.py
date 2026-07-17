import glob

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    desktop_active = content.count('class="nav-link text-strong font-medium"')
    mobile_active = content.count('class="text-strong block px-3 py-2 rounded-md text-base font-medium"')
    
    if desktop_active > 1:
        print(f'{file} has {desktop_active} active links in desktop menu')
    if mobile_active > 1:
        print(f'{file} has {mobile_active} active links in mobile menu')

print('Check complete.')
