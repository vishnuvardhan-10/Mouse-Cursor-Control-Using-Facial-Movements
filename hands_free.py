"""Face mouse. Open mouth for one second and close to start or pause.
Keep it open for four seconds to quit. No keyboard input required after launch.
"""
from pathlib import Path
from time import monotonic
from statistics import median

class Controls:
    def __init__(self):
        self.active = self.scroll = self.ready = False
        self.anchor = self.mouth = self.eye = self.previous = None
        self.samples = []
        self.message = 'Look straight with both eyes open'
        self.last = -10

    def update(self, t, left, right, mouth, nose):
        if self.previous is not None and t - self.previous > .8:
            self.__init__()
        self.previous = t
        if mouth > (.38 if self.mouth is not None else .5):
            self.ready = False
            self.eye = None
            if self.mouth is None:
                self.mouth = t
            seconds = t - self.mouth
            if seconds >= 4:
                return 'quit'
            target = 'pause' if self.active else 'start'
            if len(self.samples) < 24:
                self.message = 'Close to calibrate or hold 4s to quit'
            elif seconds < 1:
                self.message = 'Hold open for 1 second'
            else:
                self.message = f'Close to {target} or hold {4-seconds:.1f}s more to quit'
            return
        if self.mouth is not None:
            duration = t - self.mouth
            self.mouth = None
            if duration >= 1 and len(self.samples) == 24:
                self.active = not self.active
                self.anchor = nose
                self.scroll = False
                self.message = 'Center set' if self.active else 'Paused'
                return
        if len(self.samples) < 24:
            if min(left,right) > .12:
                self.samples.append((left,right))
            self.message = f'Look ahead, both eyes open  {len(self.samples)}/24'
            if len(self.samples) == 24:
                self.base = tuple(map(median,zip(*self.samples)))
                self.message = 'Open mouth 1s then close to start'
            return
        if not self.active:
            self.message = 'Open mouth 1s then close to start'
            return
        l, r = left/self.base[0], right/self.base[1]
        if min(l,r) >= .84:
            self.ready = True
            self.eye = None
            if t - self.last > .6:
                self.message = 'Wink to click. Close both eyes to toggle scroll'
                return 'move'
            return
        if not self.ready:
            return
        side = ('scroll' if max(l,r) < .72 else
                'left' if l < .72 and r > .82 else
                'right' if r < .72 and l > .82 else None)
        if not side:
            self.eye = None
            return
        if self.eye != side:
            self.eye, self.start = side, t
        self.message = 'Hold ' + side
        if t - self.start >= (.85 if side == 'scroll' else .25) and t-self.last >= .6:
            self.ready = False
            self.last = t
            if side == 'scroll':
                self.scroll = not self.scroll
                self.message = 'Scroll mode' if self.scroll else 'Pointer mode'
            else:
                self.message = side.upper() + ' click'
                return side

def main():
    import cv2
    import dlib
    import numpy as np
    import pyautogui as mouse
    from utils import eye_aspect_ratio, mouth_aspect_ratio
    folder = Path(__file__).resolve().parent
    paths = [p / name for p in (folder, folder.parent, Path.home()/'OneDrive/Desktop', Path.home()/'Desktop')
             for name in ('shape_predictor_68_face_landmarks.dat','shape_predictor_68_face_landmarks (2).dat')]
    model = next((p for p in paths if p.is_file()),None)
    if not model:
        raise FileNotFoundError('Place shape_predictor_68_face_landmarks.dat beside hands_free.py')
    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor(str(model))
    control = Controls()
    camera = cv2.VideoCapture(0)
    width,height = mouse.size()
    mouse.PAUSE = .01
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print('Camera unavailable')
                break
            frame = cv2.resize(cv2.flip(frame,1),(640,round(640*frame.shape[0]/frame.shape[1])))
            gray = np.ascontiguousarray(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY),dtype=np.uint8)
            faces = detector(gray,0)
            if len(faces) != 1:
                control = Controls()
                control.message = 'Show exactly one face to recalibrate'
            else:
                points = np.array([(p.x,p.y) for p in predictor(gray,faces[0]).parts()])
                nose = tuple(map(int,points[30]))
                action = control.update(monotonic(),eye_aspect_ratio(points[36:42]),
                    eye_aspect_ratio(points[42:48]),mouth_aspect_ratio(points[48:68]),nose)
                if action == 'quit':
                    break
                if action in ('left','right'):
                    mouse.click(button=action)
                if control.active:
                    x,y = control.anchor
                    cv2.rectangle(frame,(x-35,y-25),(x+35,y+25),(0,255,0),1)
                    cv2.circle(frame,nose,4,(255,255,0),-1)
                    if action == 'move':
                        dx,dy = nose[0]-x,nose[1]-y
                        if control.scroll:
                            if abs(dy)>25:
                                mouse.scroll(2 if dy<0 else -2)
                        elif abs(dx)>35 or abs(dy)>25:
                            px,py = mouse.position()
                            ax = int(np.clip(dx*.19,-17,17)) if abs(dx)>35 else 0
                            ay = int(np.clip(dy*.19,-17,17)) if abs(dy)>25 else 0
                            mouse.moveTo(max(1,min(width-2,px+ax)),max(1,min(height-2,py+ay)))
            status = ('SCROLL' if control.scroll else 'ACTIVE') if control.active else 'PAUSED'
            for i,line in enumerate([status,control.message,'Mouth: 1s then close = start/pause  |  4s = quit']):
                for color,weight in [((0,0,0),4),((0,255,255),1)]:
                    cv2.putText(frame,line,(10,24+i*25),cv2.FONT_HERSHEY_SIMPLEX,.58,color,weight)
            cv2.imshow('Hands-free mouse',frame)
            if cv2.waitKey(1) & 255 == 27:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
