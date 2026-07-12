import pygame
import time,os,random
import math
import tkinter as tk
import sys
import cv2
import numpy as np
import json

#exe_dir = sys.executable
#thisdir0 = os.path.realpath(exe_dir)

thisdir0 = 'C:\\Program Files (x86)\\1interesting\\z\\gde\\BINgrOS启动\\1111111111.py'


def get_input():
    window = tk.Tk()
    label = tk.Label(window, text="请输入数字，输入st进入设置界面。\n 0:猪中校歌 \n 1:ぱぴぷぴぷぴぱ \n 2:青芽 \n 3:KING \n 4:アイドル \n 5:恋爱サーキュレーション \n 6:一梦千宵 \n 7:使一颗心免于哀伤 \n 8:インドア系ならトラックメイカー \n 9.あの世行きのバスに乗ってさらば。 \n 10:Terrasphere \n 114514:今年も「雪降り、メリクリ」目指して頑張ります！！")
    label.pack()
    entry = tk.Entry(window)
    entry.pack()
    button = tk.Button(window, text="确定", command=lambda:song_get(entry,window))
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

    settings_label = tk.Label(settings_window, text="设置(输入数字)\n1：按键修改\n2：流速修改")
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
    else:
        settings_window.destroy()
        get_input()
def pressbutton_setting():
    press_button_setting_window=tk.Tk()
    press_button_setting_label = tk.Label(press_button_setting_window, text="请输入按键")
    press_button_setting_label.pack()
    entrypb=tk.Entry(press_button_setting_window)
    entrypb.insert(0, "pygame.K_")  
    entrypb.pack()
    buttonst1 = tk.Button(press_button_setting_window, text="确定1",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=1))
    buttonst2 = tk.Button(press_button_setting_window, text="确定2",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=2))
    buttonst3 = tk.Button(press_button_setting_window, text="确定3",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=3))
    buttonst4 = tk.Button(press_button_setting_window, text="确定4",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=4))
    buttonst6 = tk.Button(press_button_setting_window, text="确定6",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=6))
    buttonst7 = tk.Button(press_button_setting_window, text="确定7",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=7))
    buttonst8 = tk.Button(press_button_setting_window, text="确定8",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=8))
    buttonst9 = tk.Button(press_button_setting_window, text="确定9",command=lambda: get_press_button_setting(entrypb,press_button_setting_window,i=9))
    button3=tk.Button(press_button_setting_window, text="返回",command=lambda: back_button_setting_window(press_button_setting_window))


    buttonst1.pack()
    buttonst2.pack()
    buttonst3.pack()
    buttonst4.pack()
    buttonst6.pack()
    buttonst7.pack()
    buttonst8.pack()
    buttonst9.pack()
    button3.pack()

    press_button_setting_window.mainloop()
def get_press_button_setting(entrypb,press_button_setting_window,i):
    global pypresskeys
    config['keys'][i]=entrypb.get()
    print('设置成功')
def back_button_setting_window(press_button_setting_window):
    press_button_setting_window.destroy()
    show_settings_window()

def speed_setting():
    speed_setting_window = tk.Tk()
    speed_setting_label = tk.Label(speed_setting_window, text="请输入流速")
    speed_setting_label.pack()
    entrysp = tk.Entry(speed_setting_window)
    entrysp.insert(0, "1")  
    entrysp.pack()
    button2 = tk.Button(speed_setting_window, text="确定",command=lambda: get_speed(entrysp,speed_setting_window))
    button2.pack()
    speed_setting_window.mainloop()
def get_speed(entrysp,speed_setting_window):
    
    spst=entrysp.get()
    if float(spst) in range(0,4):
        config['speed']=float(spst)
        with open('config.json', 'w') as f:
            json.dump(config, f)
        speed_setting_window.destroy()
        show_settings_window()
        print('速度设置已生效')
    else:
        speed_setting_window.destroy()
        show_settings_window()
        print('输入错误')

thisdir =thisdir0[:-13]+'\\'
config_json = thisdir+'config.json'
with open(config_json, 'r') as f:
    config = json.load(f)
get_input()
gaijian = {int(key): getattr(pygame, value) for key, value in config['keys'].items()}

FILE={'playfile':song,}
sqrt,power = math.sqrt,math.pow
screen_height=800
screen_width=800
size = [screen_height,screen_width]
simple =False
screen = pygame.display.set_mode((screen_height, screen_width))
running=True
bgimgfiles=None
musicfile=None
txtfile=None
spst=float(config['speed'])
files = os.listdir(thisdir+FILE['playfile'])
for i in files:
    part=os.path.splitext(i)

    if part[1] in ['.wav','.mp3']:musicfile = thisdir+FILE['playfile']+'/'+i
    if part[1] in ['.lhs']:txtfile = thisdir+FILE['playfile']+'/'+i


    if part[1] in ['.mp4']:
        bgimgfiles = thisdir+FILE['playfile']+'/'+i

if not musicfile or not txtfile:
    raise ValueError('不存在')
cap = cv2.VideoCapture(bgimgfiles)
music_loaded = False


screen = pygame.display.set_mode(size)
pygame.display.set_caption('BINgrOS启动')


circlefilerange = [1] 

missedbefore = 3000
missedafter  = 3000
codes = ['bad','good','perfect'][::-1]
pygame.mixer.init()
pygame.mixer.music.load(musicfile)
clock = pygame.time.Clock()

def spesort(item):
    return item[1]
def loadrhythm():
    showlist = []
    with open(txtfile,'r',encoding='utf8') as f:
        for i in f.readlines(): 
            i = i.strip().split(' ')
            speed = random.uniform(1.2,2)
            speed = 1/float(spst)
            i[1] = float(i[1])-speed
            if i[1]<0:
                speed = speed-i[1]
                i[1]=0
            i.append(speed)
            showlist.append(i)
    showlist.sort(key=spesort)
    return showlist
rhythmcircle = []
for i in circlefilerange:
    rhythmcircle.append([])
    imgfile = thisdir+'image/%d/'%i
    files = os.listdir(imgfile)
    for i in files:
        rhythmcircle[-1].append(pygame.image.load(imgfile+i).convert_alpha())

showlist = loadrhythm()
jsbad=0
jsgood=0
jsperfect=0
class Ways:
    def __init__(self):
        self.imglist = []
    def update(self):
        self.check()
        for index,i in enumerate(self.imglist):
            self.imglist[index]=i.update(time.time()) if type(i)==Imgs else i.update()
    def add(self,pos,center,speed,degree):
        i=Imgs(pos,center,speed,degree)
        self.imglist.append(i)
        if 15<=degree<30: pypresskeys['6'].append(i);pypresskeys['3'].append(i)
        elif 30<=degree<60: pypresskeys['3'].append(i)
        elif 60<=degree<75: pypresskeys['3'].append(i);pypresskeys['2'].append(i)
        elif 75<=degree<105: pypresskeys['2'].append(i)
        elif 105<=degree<120: pypresskeys['2'].append(i);pypresskeys['1'].append(i)
        elif 120<=degree<150: pypresskeys['1'].append(i)
        elif 150<=degree<165: pypresskeys['1'].append(i);pypresskeys['4'].append(i)
        elif 165<=degree<195: pypresskeys['4'].append(i)
        elif 195<=degree<210: pypresskeys['4'].append(i);pypresskeys['7'].append(i)
        elif 210<=degree<240: pypresskeys['7'].append(i)
        elif 240<=degree<255: pypresskeys['7'].append(i);pypresskeys['8'].append(i)
        elif 255<=degree<285: pypresskeys['8'].append(i)
        elif 285<=degree<300: pypresskeys['8'].append(i);pypresskeys['9'].append(i)
        elif 300<=degree<330: pypresskeys['9'].append(i)
        elif 330<=degree<345: pypresskeys['9'].append(i);pypresskeys['6'].append(i)
        else: pypresskeys['6'].append(i)

    def press(self,key):
        keys = pygame.key.get_pressed()
        if keys[gaijian[1]]:
            key='1'
        elif keys[gaijian[2]]:
            key='2'
        elif keys[gaijian[3]]:
            key='3'
        elif keys[gaijian[4]]:
            key='4'
        elif keys[gaijian[6]]:
            key='6'
        elif keys[gaijian[7]]:
            key='7'
        elif keys[gaijian[8]]:
            key='8'
        elif keys[gaijian[9]]:
            key='9'
        else:
           return 
        if pypresskeys[key]:
            d=pypresskeys[key][0].distance()
            missed = missedafter if pypresskeys[key][0].outrange() else missedbefore
            scorepandingctrl=int(d//(missed/10))
            if scorepandingctrl==0:
                scorepanding=0
            elif scorepandingctrl>=1 and scorepandingctrl<=5:
                scorepanding=1
            else:
                scorepanding=2
                
            if d<missed and not pypresskeys[key][0].pressed:
                showscore.add(codes[scorepanding])
                pypresskeys[key][0].pressed=True
                combo.add()
                global jsperfect,jsgood,jsbad
                if scorepanding==0:
                    jsperfect+=1
                    return jsperfect
                elif scorepanding==1:
                    jsgood+=1
                    return jsgood
                elif scorepanding==2:
                    jsbad+=1
                    return jsbad

    def check(self):
        for i in self.imglist[::-1]:
            if not i.alive:
                self.imglist.remove(i)
                if type(i)==Imgs:
                    degree=i.degree
                    if 15<=degree<30: pypresskeys['6'].remove(i);pypresskeys['3'].remove(i)
                    elif 30<=degree<60: pypresskeys['3'].remove(i)
                    elif 60<=degree<75: pypresskeys['3'].remove(i);pypresskeys['2'].remove(i)
                    elif 75<=degree<105: pypresskeys['2'].remove(i)
                    elif 105<=degree<120: pypresskeys['2'].remove(i);pypresskeys['1'].remove(i)
                    elif 120<=degree<150: pypresskeys['1'].remove(i)
                    elif 150<=degree<165: pypresskeys['1'].remove(i);pypresskeys['4'].remove(i)
                    elif 165<=degree<195: pypresskeys['4'].remove(i)
                    elif 195<=degree<210: pypresskeys['4'].remove(i);pypresskeys['7'].remove(i)
                    elif 210<=degree<240: pypresskeys['7'].remove(i)
                    elif 240<=degree<255: pypresskeys['7'].remove(i);pypresskeys['8'].remove(i)
                    elif 255<=degree<285: pypresskeys['8'].remove(i)
                    elif 285<=degree<300: pypresskeys['8'].remove(i);pypresskeys['9'].remove(i)
                    elif 300<=degree<330: pypresskeys['9'].remove(i)
                    elif 330<=degree<345: pypresskeys['9'].remove(i);pypresskeys['6'].remove(i)
                    else: pypresskeys['6'].remove(i)

combomax=0
jsmiss=0  
numberlist = []
if len(numberlist) > 0:
    numberlist.clear()
for i in list('0123456789'):
    numberlist.append(pygame.image.load(thisdir+'image/num/default-%s.png'%i))
class Combo3:
    def __init__(self,center,w,h):
        self.centers = [(center[0]-2*w,center[1]),(center[0]-w,center[1]),center]
        self.updating = [False,False,False]
        self.speed = 10
        self.center =center
        self.sufs = [pygame.Surface((w,h)).convert_alpha() for i in range(3)]
        self.combo = 0
        self.updatepool = [[],[],[]]
        self.string = '--0'
        self.weight = w
        self.height = h
        self.rect = pygame.Rect(0,0,w,h)
    def _to_string(self):
        return '-'*(3-len(str(self.combo)))+str(self.combo)

    def add(self):
        self.combo+=1
        string = self._to_string()
        old = '-' if self.string[2]=='-' else int(self.string[2])
        self.updatepool[2].append([int(string[2]),old,self.height])
        if self.combo%10 == 0 and self.combo>8:
            old = '-' if self.string[1]=='-' else int(self.string[1])
            self.updatepool[1].append([string[1],old,self.height])
        if self.combo%100 == 0 and self.combo>88:
            old = '-' if self.string[0]=='-' else int(self.string[0])
            self.updatepool[0].append([string[0],old,self.height])
        self.string = string
        global combomax
        if combomax<self.combo:
            combomax=self.combo
            return combomax
          
    def miss(self):
        self.combo=0
        self.string='--0'
        global jsmiss
        jsmiss+=1
        return jsmiss
    def update(self):
        for i in range(3):
            self.sufs[i].fill((0,0,0,0))
        if self.combo==0:return
        for i,j in enumerate(self.updatepool):
            if not j:
                self.updating[i]=False
                if self.string[i]!='-':
                    self.sufs[i].blit(numberlist[int(self.string[i])],(0,0))
                continue
            elif j and not self.updating[i]: self.updating[i] = True
            else:
                j[0][2]-=self.speed
                j[0][2] = j[0][2] if j[0][2]>=0 else 0
                new,old=j[0][:2]
                self.sufs[i].blit(numberlist[int(new)],(0,j[0][2]))
                if old!='-':
                    self.sufs[i].blit(numberlist[int(old)],(0,j[0][2]-self.height))
                if j[0][2]<=0:
                    self.updating[i]=False
                    self.updatepool[i].pop(0)
        for i in range(3):
            self.rect.center = self.centers[i]
            screen.blit(self.sufs[i],self.rect)

combo = Combo3((775,27),49,54)

class Showscore:
    def __init__(self):
        file = thisdir+'image/score/'
        self.score = {'miss':pygame.image.load(file+'0.png'),
                      'bad':pygame.image.load(file+'1.png'),
                      
                      'good':pygame.image.load(file+'3.png'),
                      
                      'perfect':pygame.image.load(file+'5.png')}
        self.imglist = []
        if len(self.imglist) > 0:
            numberlist.clear()
        self.max = 2
        self.rect = pygame.Rect(0,0,181,99)
        self.rect.center = (400,400)
    def add(self,code):
        self.imglist.append([self.score[code],0])
    def update(self):
        if self.imglist:
            screen.blit(self.imglist[0][0],self.rect)
            self.imglist[0][1] += 1
            if self.imglist[0][1]>=self.max:
                self.imglist.pop(0)
showscore = Showscore()

def mysort(item):
    return int(item[19:-4])
delist = []
imgfile = thisdir+'image/8/'
files = os.listdir(imgfile)
files.sort(key=mysort)
for i in files:
    delist.append(pygame.image.load(imgfile+i))
class Decorate:
    def __init__(self):
        self.count = 0
        self.max = len(delist)
        self.rect=delist[0].get_rect()
        self.rect.center=[400,400]
    def update(self):
        screen.blit(delist[self.count],self.rect)
        self.count = self.count+1 if self.count<len(delist)-1 else 0
decorate = Decorate()

def xor(a,b):
    if a and b or not a and not b: return False
    return True

class Imgs:
    def __init__(self,pos,center,speed,degree):
        self.starttime =time.time()
        self.imglist = random.choice(rhythmcircle)
        self.count = len(self.imglist)-1
        self.count = 0
        self.speed = speed
        self.center = center
        self.degree = degree
        self.max = len(self.imglist)
        self.alive = True
        self.rect = self.imglist[0].get_rect()
        self.minx = True if pos[0]<=self.center[0] else False
        self.miny = True if pos[1]<=self.center[1] else False
        self.pressed = False
        self.pos = pos
        self.finish = pos.copy()
    def distance(self):
        return power(self.finish[0]-self.center[0],2)+power(self.finish[1]-self.center[1],2)
    def outrange(self):
        return power(self.finish[0]-400,2)+power(self.finish[1]-400,2)>366*366
    def update(self,t):
        if not self.alive:return
        img = self.imglist[self.count]
        if self.count<10: self.count+=1
        if not self.pressed:
            posx = abs(self.center[0]-self.pos[0])*(t-self.starttime)/self.speed
            posy = abs(self.center[1]-self.pos[1])*(t-self.starttime)/self.speed
            if self.minx:
                x=self.pos[0]+posx
            else :
                x=self.pos[0]-posx
            posy = posy if self.miny else -posy
            y=self.pos[1]+posy
            self.finish = [x,y]
        else:
            x,y = self.finish
        d = power(x-self.center[0],2)+power(y-self.center[1],2)
        if d>=1000 and not self.pressed and power(x-400,2)+power(y-400,2)>366*366:
            way.imglist.append(Imgs2(self.center))
            showscore.add('miss')
            combo.miss()
            self.alive=False
            return self
        if self.pressed:
            self.count=self.count+1
            self.alive=False
        if self.count>=self.max-1:
            self.alive = False
            
        self.rect.center = (round(x),round(y))
        screen.blit(img,self.rect)
        return self

missdecircle = []
imgfile = thisdir+'image/4/'
files = os.listdir(imgfile)
for i in files:
    missdecircle.append(pygame.image.load(imgfile+i))

class Imgs2:
    def __init__(self,pos):
        self.imglist = missdecircle
        self.count = 0
        self.max = len(missdecircle)
        self.alive = True
        self.rect = self.imglist[0].get_rect()
        self.rect.center = pos
    def update(self):
        if not self.alive: return self
        img = self.imglist[self.count]
        screen.blit(img,self.rect)
        self.count+=1
        if self.count>=self.max-1:
            self.alive = False
        return self

pressdict = {'1':(202,247), '2':(247,292),  '3':(292,337), '4':(157,202), '6':(337,382), '7':(112,157), '8':(67,112), '9':(22,67)}

presssimpledict = {'1':225, '2':270, '3':315, '4':180,'6':0,'7':135,'8':90,'9':45}

pypresskeys = {'1':[],'2':[],'3':[],'4':[],'6':[],'7':[],'8':[],'9':[]}

def addshows():
    if showlist and time.time()-starttime>=showlist[0][1]:
        item = showlist.pop(0)
        if not simple:
            degree=random.randint(pressdict[item[0]][0],pressdict[item[0]][1])
        else:
            degree=presssimpledict[item[0]]
        degree = degree%360
        posX = 366*math.cos(math.radians(degree))+400
        posY = 366*math.sin(math.radians(degree))+400
        way.add([400,400],[posX,posY],item[2],degree)

way = Ways()
fiximg = pygame.image.load(thisdir+'image/bigcircle.png')
rect = fiximg.get_rect()
rect.center = (400,400)
pygame.mixer.music.play(1,0)
starttime = time.time()
zzdf=''
zzdj=''
while True:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print('perfect',jsperfect)
            print('good',jsgood)
            print('bad',jsbad)
            print('miss',jsmiss)
            print('连击',combomax)
            if int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss)==0:
                zzdf=str(0)
            else:
                zzdf=str(int(950000*(int(jsperfect)+int(jsgood)*0.75+int(jsbad)*0)/(int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss))+50000*int(combomax)/(int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss)) ))
            print('得分',zzdf)
            if jsperfect==int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss) and int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss)!=0:
                zzdj='ALL PERFECT'
            elif combomax==int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss) and int(jsperfect)+int(jsgood)+int(jsbad)+int(jsmiss)!=0:
                zzdj='FULL COMBO'
            else:
                if int(zzdf)<600000:
                    zzdj='F'
                elif int(zzdf)<800000:
                    zzdj='C'
                elif int(zzdf)<880000:
                    zzdj='B'
                elif int(zzdf)<920000:
                    zzdj='A'
                elif int(zzdf)<960000:
                    zzdj='V'
            print('等级',zzdj)
            pygame.quit()
            pygame.time.delay (5000)
            os._exit(0)
            exit()

        elif event.type == pygame.KEYDOWN:
            way.press(event.key)


    if cap.isOpened():
        success, frame = cap.read()
        if success:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = np.rot90(frame, 3)
            frame = np.fliplr(frame)


            frame_height, frame_width, _ = frame.shape
            scale = max(screen_width / frame_width, screen_height / frame_height)
            new_width, new_height = int(frame_width * scale), int(frame_height * scale)
            frame = cv2.resize(frame, (new_width, new_height))


            x_offset = -(screen_width) / 2
            y_offset = 0

            frame_surface = pygame.surfarray.make_surface(frame)
            screen.blit(frame_surface, (x_offset, y_offset))

        else:
            cap.release()   
    screen.blit(fiximg,rect)
    decorate.update()
    addshows()
    way.update()
    showscore.update()
    combo.update()
    FPS = clock.tick(30) 
    pygame.display.flip()   
    if music_loaded and not pygame.mixer.music.get_busy():
        pygame.mixer.music.play(-1)
                
