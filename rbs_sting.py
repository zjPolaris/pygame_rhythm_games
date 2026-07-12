global jsmiss
global jsgood
global combomax
global jsbad
global jsperfect
import pygame
import time
import os
import random
import math
import tkinter as tk
import sys
import cv2
import numpy as np
import json

exe_dir = sys.executable
thisdir0 = os.path.realpath(exe_dir)
#thisdir0 = "C:\\Users\\hp\\Desktop\\新建文件夹\\111111111111"
autoctrl=False
def get_input():
    window = tk.Tk()
    label = tk.Label(window, text='请输入数字:\n 0:猪中校歌 \n 1:ぱぴぷぴぷぴぱ \n 2:青芽 \n 3:KING \n 4:アイドル \n 5:恋爱サーキュレーション \n 6:一梦千宵 \n 114514:今年も「雪降り、メリクリ」目指して頑張ります！！')
    label.pack()
    entry = tk.Entry(window)
    entry.pack()
    button = tk.Button(window, text='确定', command=lambda:song_get(entry,window))
    button.pack()
    window.mainloop()
def song_get(entry,window):
    global song
    song= entry.get()
    if song == 'st':
        song=None
        window.destroy()
        show_settings_window()
    else:
        window.destroy()
def show_settings_window():
    settings_window = tk.Tk()
    settings_label=tk.Label(settings_window,text="设置（输入数字，无选项返回）\n1：设置按键 \n2：设置速度 \n3：延迟调整")
    settings_label.pack()
    entryst = tk.Entry(settings_window)
    entryst.pack()
    button1 = tk.Button(settings_window, text="确定",command=lambda: get_setting(entryst,settings_window))
    button1.pack()
    settings_window.mainloop()
def get_setting(entryst,settings_window):
    stgt=entryst.get()
    if stgt=='1':
        settings_window.destroy()
        pressbutton_setting()
    elif stgt=='2':
        settings_window.destroy()
        speed_setting()
    elif stgt=='3':
        settings_window.destroy()
        delay_fixing()
    else:
        settings_window.destroy()
        get_input()
def pressbutton_setting():
    press_button_setting_window=tk.Tk()
    press_button_setting_label = tk.Label(press_button_setting_window, text="请输入按键")
    press_button_setting_label.pack()
    entrypb=tk.Entry(press_button_setting_window)
    entrypb.insert(0, "K_")
    entrypb.pack()
    buttonst1 = tk.Button(press_button_setting_window, text="确定1",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=1))
    buttonst2 = tk.Button(press_button_setting_window, text="确定2",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=2))
    buttonst3 = tk.Button(press_button_setting_window, text="确定3",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=3))
    buttonst4 = tk.Button(press_button_setting_window, text="确定4",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=4))
    button3=tk.Button(press_button_setting_window, text="返回",command=lambda: back_button_setting_window(press_button_setting_window))
    buttonst1.pack()
    buttonst2.pack()
    buttonst3.pack()
    buttonst4.pack()
    button3.pack()
    press_button_setting_window.mainloop()
def get_press_button_setting(entrypb,i):
    global pypresskeys
    config['keys'][i]=entrypb.get()
    print("设置成功")
def back_button_setting_window(press_button_setting_window):
    press_button_setting_window.destroy()
    show_settings_window()
def speed_setting():
    speed_setting_window = tk.Tk()
    speed_setting_label = tk.Label(speed_setting_window,  text="请输入流速(0~4不含边界)")
    speed_setting_label.pack()
    entrysp = tk.Entry(speed_setting_window)
    entrysp.insert(0, "1")
    entrysp.pack()
    button2 = tk.Button(speed_setting_window,  text="确定",command=lambda: get_speed(entrysp,speed_setting_window))
    button2.pack()
    speed_setting_window.mainloop()
def get_speed(entrysp,speed_setting_window):
    spst=entrysp.get()
    if float(spst) in range(0,4):
        config['speed']=float(spst)
        with open( 'config.json','w') as f:
           json.dump(config, f)
        speed_setting_window.destroy()
        show_settings_window()
        print("速度设置成功")
    else:
        speed_setting_window.destroy()
        show_settings_window()
        print("输入错误")
def delay_fixing():
    delay_fixing_window = tk.Tk()
    delay_label = tk.Label(delay_fixing_window, text="请输入延迟")
    delay_label.pack()
    entrydl=tk.Entry(delay_fixing_window)
    entrydl.insert(0, "0")
    entrydl.pack()
    button4 = tk.Button(delay_fixing_window, text="确定",command=lambda: get_delay(entrydl,delay_fixing_window))
    button4.pack()
    delay_fixing_window.mainloop()
def get_delay(entrydl,delay_fixing_window):
    delay=entrydl.get()
    if int(delay) in range(0,1000):
        config['delay']=int(delay)
        with open( 'config.json','w') as f:
           json.dump(config, f)
        delay_fixing_window.destroy()
        show_settings_window()
        print("延迟设置成功")
    else:
        delay_fixing_window.destroy()
        show_settings_window()
        print("输入错误")

thisdir = thisdir0[:-13] + '\\'
config_json = thisdir+'config.json'
with open(config_json,'r') as f:
    config = json.load(f)
get_input()
gaijian = {int(key): getattr(pygame, value) for key, value in config['keys'].items()}
FILE={ 'playfile':song}
sqrt, power = (math.sqrt, math.pow)
screen_height = 800
screen_width = 800
size = [screen_height, screen_width]
simple = False
screen = pygame.display.set_mode((screen_height, screen_width))
running = True
bgimgfiles = None
musicfile = None
txtfile = None
spst=float(config[ 'speed'])
files = os.listdir(thisdir + FILE['playfile'])
delay = int(config['delay'])
for i in files:
    part = os.path.splitext(i)
    if part[1] in ['.wav', '.mp3']:
        musicfile = thisdir + FILE['playfile'] + '/' + i
    if part[1] in ['.lhs']:
        txtfile = thisdir + FILE['playfile'] + '/' + i
    if part[1] in ['.mp4']:
        bgimgfiles = thisdir + FILE['playfile'] + '/' + i
if not musicfile or not txtfile:
    raise ValueError('不存在')
cap = cv2.VideoCapture(bgimgfiles)
music_loaded = False
pygame.time.delay(1000)
pygame.mixer.init()
pygame.mixer.music.load(musicfile)
pygame.mixer.music.play(1, 0)
pygame.time.delay(delay)
screen = pygame.display.set_mode(size)
pygame.display.set_caption('BINgrOS启动')
circlefilerange = [1,2,3,5,6,7,9,10]
missedbefore = 12000
missedafter = 12000
codes = ['bad', 'good', 'perfect'][::-1]

clock = pygame.time.Clock()

def spesort(item):
    return item[1]

def loadrhythm():
    showlist = []
    with open(txtfile, 'r', encoding='utf8') as f:
        for i in f.readlines():
            i = i.strip().split(' ')
            speed = random.uniform(1.2, 2)
            speed = 2/float(spst)
            i[1] = float(i[1]) - speed
            if i[1] < 0:
                speed = speed - i[1]
                i[1] = 0
            i.append(speed)
            showlist.append(i)
    showlist.sort(key=spesort)
    return showlist
rhythmcircle = []
for i in circlefilerange:
    rhythmcircle.append([])
    imgfile = thisdir + 'image/%d/' % i
    files = os.listdir(imgfile)
    for i in files:
        rhythmcircle[-1].append(pygame.image.load(imgfile + i).convert_alpha())
showlist = loadrhythm()
jsbad = 0
jsgood = 0
jsperfect = 0

class Ways:

    def __init__(self):
        self.imglist = []

    def update(self):
        self.check()
        for index, i in enumerate(self.imglist):
            self.imglist[index] = i.update(time.time()) if type(i) == Imgs else i.update()

    def add(self, pos, center, speed, degree):
        i = Imgs(pos, center, speed, degree)
        self.imglist.append(i)
        if  degree ==1 or degree == 6:
            pypresskeys['1'].append(i)
        elif  degree==2 or degree == 7:
            pypresskeys['2'].append(i)
        elif degree==3 or degree == 8:
            pypresskeys['3'].append(i)
        elif degree==4 or degree == 9:
            pypresskeys['4'].append(i)

    def press(self, key):
        keys = pygame.key.get_pressed()
        if keys[gaijian[1]]:
            key = '1'
        elif keys[gaijian[2]]:
            key = '2'
        elif keys[gaijian[3]]:
            key = '3'
        elif keys[gaijian[4]]:
            key = '4'
        else:
            return None
        if key:
            self.handle_key_press(key)
            return key

    def handle_key_press(self, key):
        global jsperfect, jsgood, jsbad
        if pypresskeys[key]:
            d = pypresskeys[key][0].distance()
            missed = missedafter if pypresskeys[key][0].outrange() else missedbefore
            scorepandingctrl = int(d // (missed / 10))
            scorepanding = min(2, max(0, scorepandingctrl))
            if d < missed and (not pypresskeys[key][0].pressed):
                showscore.add(codes[scorepanding])
                pypresskeys[key][0].pressed = True
                combo.add()
                if scorepanding == 0:
                    jsperfect += 1
                if scorepanding == 1:
                    jsgood += 1
                if scorepanding == 2:
                    jsbad += 1
                    

    def check(self):
        for i in self.imglist[::-1]:
            if not i.alive:
                self.imglist.remove(i)
                if type(i) == Imgs:
                    degree = i.degree
                    if  degree ==1 or degree == 6:
                        pypresskeys['1'].remove(i)
                    elif  degree==2 or degree == 7:
                        pypresskeys['2'].remove(i)
                    elif degree==3 or degree == 8:
                        pypresskeys['3'].remove(i)
                    elif degree==4 or degree == 9:
                        pypresskeys['4'].remove(i)

combomax = 0
jsmiss = 0
numberlist = []
if len(numberlist) > 0:
    numberlist.clear()
for i in list('0123456789'):
    numberlist.append(pygame.image.load(thisdir + 'image/num/default-%s.png' % i))

class Combo3:

    def __init__(self, center, w, h):
        self.centers = [(center[0] - 2 * w, center[1]), (center[0] - w, center[1]), center]
        self.updating = [False, False, False]
        self.speed = 10
        self.center = center
        self.sufs = [pygame.Surface((w, h)).convert_alpha() for i in range(3)]
        self.combo = 0
        self.updatepool = [[], [], []]
        self.string = '--0'
        self.weight = w
        self.height = h
        self.rect = pygame.Rect(0, 0, w, h)

    def _to_string(self):
        return '-' * (3 - len(str(self.combo))) + str(self.combo)

    def add(self):
        global combomax
        self.combo += 1
        string = self._to_string()
        old = '-' if self.string[2] == '-' else int(self.string[2])
        self.updatepool[2].append([int(string[2]), old, self.height])
        if self.combo % 10 == 0 and self.combo > 8:
            old = '-' if self.string[1] == '-' else int(self.string[1])
            self.updatepool[1].append([string[1], old, self.height])
        if self.combo % 100 == 0 and self.combo > 88:
            old = '-' if self.string[0] == '-' else int(self.string[0])
            self.updatepool[0].append([string[0], old, self.height])
        self.string = string
        if combomax < self.combo:
            combomax = self.combo
            return combomax
        return None

    def miss(self):
        global jsmiss
        self.combo = 0
        self.string = '--0'
        jsmiss += 1
        return jsmiss

    def update(self):
        for i in range(3):
            self.sufs[i].fill((0, 0, 0, 0))
        if self.combo == 0:
            return
        for i, j in enumerate(self.updatepool):
            if not j:
                self.updating[i] = False
                if self.string[i] != '-':
                    self.sufs[i].blit(numberlist[int(self.string[i])], (0, 0))
                continue
            if j and (not self.updating[i]):
                self.updating[i] = True
                continue
            j[0][2] -= self.speed
            j[0][2] = j[0][2] if j[0][2] >= 0 else 0
            new, old = j[0][:2]
            self.sufs[i].blit(numberlist[int(new)], (0, j[0][2]))
            if old != '-':
                self.sufs[i].blit(numberlist[int(old)], (0, j[0][2] - self.height))
            if j[0][2] <= 0:
                self.updating[i] = False
                self.updatepool[i].pop(0)
        for i in range(3):
            self.rect.center = self.centers[i]
            screen.blit(self.sufs[i], self.rect)
combo = Combo3((775, 27), 49, 54)

class Showscore:

    def __init__(self):
        file = thisdir + 'image/score/'
        self.score = {'miss': pygame.image.load(file + '0.png'), 'bad': pygame.image.load(file + '1.png'), 'good': pygame.image.load(file + '3.png'), 'perfect': pygame.image.load(file + '5.png')}
        self.imglist = []
        if len(self.imglist) > 0:
            numberlist.clear()
        self.max = 2
        self.rect = pygame.Rect(0, 0, 181, 99)
        self.rect.center = (400, 400)

    def add(self, code):
        self.imglist.append([self.score[code], 0])

    def update(self):
        if self.imglist:
            screen.blit(self.imglist[0][0], self.rect)
            self.imglist[0][1] += 1
            if self.imglist[0][1] >= self.max:
                self.imglist.pop(0)
showscore = Showscore()


def xor(a, b):
    if a and b or (not a and (not b)):
        return False
    return True

class Imgs:

    def __init__(self, pos, center, speed, degree):
        self.starttime = time.time()
        temp=degree-1 if degree in [1,2,3,4] else degree-2
        self.imglist = rhythmcircle[temp]
        self.count = len(self.imglist) - 1
        self.count = 0
        self.speed = speed
        self.center = center
        self.degree = degree
        self.max = len(self.imglist)
        self.alive = True
        self.rect = self.imglist[0].get_rect()
        self.minx = True if pos[0] <= self.center[0] else False
        self.miny = True if pos[1] <= self.center[1] else False
        self.pressed = False
        self.pos = pos
        self.finish = pos.copy()

    def distance(self):
        return power(self.finish[0] - self.center[0], 2) + power(self.finish[1] - self.center[1], 2)

    def outrange(self):
        return power(self.finish[0] - 400, 2) + power(self.finish[1] -400, 2) > 366*366

    def update(self, t):
        if not self.alive:
            return
        img = self.imglist[self.count]
        if self.count < 10:
            self.count += 1
        if not self.pressed:
            time_diff = t - self.starttime
            angle = time_diff / self.speed * math.pi 
            x = 400 - 300 * math.cos(angle)
            y = 400 - 300 * math.sin(angle) + 100
            self.finish = [x, y]
        else:
            x, y = self.finish
        d = power(x - self.center[0], 2) + power(y - self.center[1], 2)
        if d >= 1000 and (not self.pressed) and (power(x - 400, 2) + power(y - 400, 2) > 366*366):
            way.imglist.append(Imgs2(self.center))
            showscore.add('miss')
            combo.miss()
            self.alive = False
            return self
        if self.pressed:
            self.count = self.count + 1
            self.alive = False
        if self.count >= self.max - 1:
            self.alive = False
        self.rect.center = (round(x), round(y))
        screen.blit(img, self.rect)
        return self
missdecircle = []
imgfile = thisdir + 'image/4/'
files = os.listdir(imgfile)
for i in files:
    missdecircle.append(pygame.image.load(imgfile + i))

class Imgs2:

    def __init__(self, pos):
        self.imglist = missdecircle
        self.count = 0
        self.max = len(missdecircle)
        self.alive = True
        self.rect = self.imglist[0].get_rect()
        self.rect.center = pos

    def update(self):
        if not self.alive:
            return self
        img = self.imglist[self.count]
        screen.blit(img, self.rect)
        self.count += 1
        if self.count >= self.max - 1:
            self.alive = False
        return self
presssimpledict = {'1':1, '2':2, '3': 3, '4': 4, '6': 6, '7':7, '8':8, '9':9}
pypresskeys = {'1': [], '2': [], '3': [], '4': [], '6': [], '7': [], '8': [], '9': []}

def addshows():
    if showlist:
        if time.time() - starttime >= showlist[0][1]:
            item = showlist.pop(0)
            degree = presssimpledict[item[0]]
            posX = 700
            posY = 500
            way.add([400, 400], [posX, posY], item[2], degree)
way = Ways()
fiximg = pygame.image.load(thisdir + 'image/bigcircle.png')
rect = fiximg.get_rect()
fiximg.set_alpha(128) 
rect.center = (400, 400)

starttime = time.time()
zzdf = ''
zzdj = ''
clear=0
at=None
def autoplay():
    for _,at in enumerate(list('12346789')):
        if not pypresskeys[at]:
            continue
        if pypresskeys[at][0].distance() <= 200:
            way.handle_key_press(str(int(at)%5))
            return str(int(at)%5)
        

while True:
    key=None
    screen.fill((0, 0, 0))
    if autoctrl:
        key=autoplay()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        elif event.type == pygame.KEYDOWN:  
            key=way.press(event.key)
    if cap.isOpened():
        success, frame = cap.read()
        if success:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = np.rot90(frame, 3)
            frame = np.fliplr(frame)
            frame_height, frame_width, _ = frame.shape
            scale = max(screen_width / frame_width, screen_height / frame_height)
            new_width, new_height = (int(frame_width * scale), int(frame_height * scale))
            frame = cv2.resize(frame, (new_width, new_height))
            frame = cv2.convertScaleAbs(frame, alpha=1, beta=0)
            x_offset = -screen_width / 2
            y_offset = 0
            frame_surface = pygame.surfarray.make_surface(frame)
            screen.blit(frame_surface, (x_offset, y_offset))
        else:
            cap.release()
    screen.blit(fiximg, rect)
    if key:
        screen.blit(pygame.image.load(thisdir + 'image/8/'+key+'.png').convert_alpha(),(640,450))
    addshows()
    way.update()
    showscore.update()
    combo.update()
    FPS = clock.tick(30)
    pygame.display.flip()
    if not pygame.mixer.music.get_busy():
        clear=1
        break
    if not running:
        break

pygame.quit()            
if clear==0:print('not clear')
else:print('clear')
print('perfect', jsperfect)
print('good', jsgood)
print('bad', jsbad)
print('miss', jsmiss)
print('连击', combomax)
if jsperfect + jsgood + jsbad+ jsmiss == 0:
    zzdf = 0
else:
    zzdf = int(950000 * (jsperfect+ jsgood * 0.75 + jsbad * 0) / (jsperfect + jsgood + jsbad + jsmiss) + 50000 * combomax / (jsperfect + jsgood + jsbad + jsmiss))
print('得分', zzdf)
if jsperfect == jsperfect + jsgood + jsbad + jsmiss and jsperfect + jsgood + jsbad + jsmiss != 0:
    zzdj = 'ALL PERFECT'
elif combomax == jsperfect + jsgood + jsbad + jsmiss and jsperfect + jsgood + jsbad + jsmiss != 0:
    zzdj = 'FULL COMBO'
elif int(zzdf) < 600000:
    zzdj = 'F'
elif int(zzdf) < 800000:
    zzdj = 'C'
elif int(zzdf) < 880000:
    zzdj = 'B'
elif int(zzdf) < 920000:
    zzdj = 'A'
elif int(zzdf) < 960000:
    zzdj = 'S'
elif int(zzdf) < 1000000:
    zzdj = 'V'
print('等级', zzdj)
pygame.time.delay(5000)
os._exit(0)
exit()