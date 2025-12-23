# from datetime import datetime
# def log(level:str,*args,**kwargs):
#     d = datetime.now().strftime("%H:%M:%S , %d %m %Y")
#     msg = ' '.join([arg for arg in args])
#     msg2 = ' '.join([f"{k}={v}" for k,v in kwargs.items()])
#     print(f"{[d]} {level.upper()}: {msg} {msg2}")
    
from datetime import datetime

def log(level:str,*args,**kwargs):
    msg = [f"{k}={v}" for k,v in kwargs.items()]
    print(f"[{datetime.now().strftime('%H:%M:%S , %d %m %Y')}][{level.upper()}] {' '.join(args)} { ' '.join(msg)}")
