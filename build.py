import PyInstaller.__main__

PyInstaller.__main__.run([
    'src/doa.py',
    '--onefile',
    '--console',
    '--name=DoaConverter',
    '--distpath=dist',
    '--workpath=build',
])