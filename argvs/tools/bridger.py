from tools import *
ar = argvs()
ar.add_param(1, 'resize', tools.shell_tools.image.resize)
ar.add_param(1, 'crop', shell_tools.image.crop)
ar.init_all()