import os
line = 'I hit "Remind Me Later" on my breakdown until it forced a 3 AM restart.'
print(line)
open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),'entry.txt'),'w').write(line)
