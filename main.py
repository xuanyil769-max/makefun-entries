import os
line = 'I spent 30 years in the character creator just to get timed out for inactivity.'
print(line)
open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),'entry.txt'),'w').write(line)




