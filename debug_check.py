import os
print('cwd:', os.getcwd())
print('cwd files:', os.listdir('.'))
print('image files:', os.listdir('./image'))
print('exists:', os.path.exists('./image/image1.jpg'))
