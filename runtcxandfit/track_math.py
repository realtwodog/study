from math import asin,pi,fabs,cos,sin
from jwmath import tracRand
from jwmath import distance
import random 




#生成周期轨迹
def track_gtroup(stander_track,runNumber):
    track_group = []
    max = len(stander_track) - 1
    startpos = random.randint(0,max)
    face = random.randint(0,1)
    for i in range(0,runNumber):
        track_group = track_group + tracRand(stander_track,startpos,face)
    return track_group


#经纬度推导相对坐标
def Ltoxy(L_oa,standerL_oa):
    px = (L_oa[0],standerL_oa[1])
    py = (standerL_oa[0],L_oa[1])
    x = distance(px,standerL_oa)
    y = distance(py,standerL_oa)
    if L_oa[0] - standerL_oa[0] < 0:
        x = -x
    if L_oa[1] - standerL_oa[1] < 0:
        y = -y
    return (x,y)

#从相对坐标反推经纬度(pre是精度)
def xytoL(xy,standerL_oa,pre):
    L_oa = [0,0]
    L_oa[0] = standerL_oa[0] + xy[0]*(pre/distance((standerL_oa[0]+pre,standerL_oa[1]),(standerL_oa[0],standerL_oa[1])))
    L_oa[1] = standerL_oa[1] + xy[1]*(pre/distance((standerL_oa[0],standerL_oa[1]+pre),(standerL_oa[0],standerL_oa[1])))
    return (L_oa[0],L_oa[1])


#将x-y向量转换为r-th向量
def xy_rth(fpos):
    r = (fpos[0]**2 + fpos[1]**2)**0.5
    th = asin(fpos[1]/r)
    dth = 2*(pi/2 - fabs(th))
    if fpos[0] >= 0 :
        dth = 0
    if th < 0:
        th = th + 2*pi
        dth = -dth
    th = th + dth
    return (r,th)


#将r-th向量转换为x-y向量
def rth_xy(rth):
    x = rth[0]*cos(rth[1])
    y = rth[0]*sin(rth[1])
    return (x,y)

#生成完整的跑道轨迹
def whole_track(four_stander):
    midpos1 = ((four_stander[0][0]+four_stander[1][0])/2,(four_stander[0][1]+four_stander[1][1])/2)
    midpos2 = ((four_stander[2][0]+four_stander[3][0])/2,(four_stander[2][1]+four_stander[3][1])/2)

    vector1 = (four_stander[0][0]-midpos1[0],four_stander[0][1]-midpos1[1])
    vector2 = ((four_stander[2][0]-four_stander[1][0])/6,(four_stander[2][1]-four_stander[1][1])/6)
    vector3 = (four_stander[2][0]-midpos2[0],four_stander[2][1]-midpos2[1])
    vector4 = ((four_stander[0][0]-four_stander[3][0])/6,(four_stander[0][1]-four_stander[3][1])/6)

    dth = pi/6
    
    vector1 = xy_rth(vector1)
    vector3 = xy_rth(vector3)
   
    real_track = []

    real_track.append(four_stander[0])  
    for i in range(0,5):
        r_xy = rth_xy((vector1[0],vector1[1]+dth*(i+1)))
        real_track.append((midpos1[0]+r_xy[0],midpos1[1]+r_xy[1]))
    real_track.append(four_stander[1])


    for i in range(0,5):
        real_track.append((four_stander[1][0]+vector2[0]*i,four_stander[1][1]+vector2[1]*i))
    real_track.append(four_stander[2])

    for i in range(0,5):
        r_xy = rth_xy((vector3[0],vector3[1]+dth*(i+1)))
        real_track.append((midpos2[0]+r_xy[0],midpos2[1]+r_xy[1]))
    real_track.append(four_stander[3])

    for i in range(0,5):
        real_track.append((four_stander[3][0]+vector4[0]*i,four_stander[3][1]+vector4[1]*i))

    return real_track

#生成完整轨迹的经纬度坐标
def track_run(stander_track):
    stander0 = Ltoxy(stander_track[0],stander_track[0])
    stander1 = Ltoxy(stander_track[1],stander_track[0])
    stander2 = Ltoxy(stander_track[2],stander_track[0])
    stander3 = Ltoxy(stander_track[3],stander_track[0])
    track_xy = whole_track([stander0,stander1,stander2,stander3])
    track_Lao = []
    for i in range(0,len(track_xy)):
        track_Lao.append(xytoL(track_xy[i],stander_track[0],1))
    return track_Lao


if __name__ == "__main__":
    import config
    import matplotlib.pyplot as plt
    print("track_math.py作为主程序运行")
    # print(xytoL((11.119492665983,0),(70,0),1))
    # print(distance((70.0001,0),(70,0)))
    real_track = [Ltoxy(i,config.standerpos[0]) for i in config.standerpos]
    real_track0 = whole_track(real_track)
    plt.plot([i[0] for i in real_track0],[i[1] for i in real_track0])
    plt.show()
