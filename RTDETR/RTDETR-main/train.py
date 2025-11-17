import warnings
warnings.filterwarnings('ignore')
from ultralytics import RTDETR

if __name__ == '__main__':
    model = RTDETR('ultralytics/cfg/models/rt-detr/rtdetr-dattention-hwd-pconvrep.yaml')
    # model.load('') # loading pretrain weights
    model.train(data='dataset/data.yaml',
                cache=False,
                imgsz=640,
                epochs=300,
                batch=8,
                workers=4,
                device='0',
               #resume='RTDETR-20241020\RTDETR-main\runs\train\exp29\weights\last.pt', # last.pt path
                project='runs/train',
                name='exp',
                )