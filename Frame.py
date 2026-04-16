import pygame
from pygame import *
import math
from math import *
import random
from random import *
import sys
from sys import *
import time
from time import *
import hashlib
from hashlib import *
py = pygame
py.init()
import SeedsLib
from SeedsLib import seeds

##

def Entity_Count(ent_count_door: int):
    ent_count = 0
    if seeds.s2575838.attack.Seek(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Figure(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Giggle(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Gloombats(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Rush(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Ambush(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Eyes(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Dupe(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Halt(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Louie(ent_count_door) == True:
        ent_count += 1
    if seeds.s2575838.attack.Jeff(ent_count_door) == True:
        ent_count += 1
    return ent_count

def Entity_Check(ent_check_door: int):
    ent_list = list(range(Entity_Count(ent_check_door)))
    ent_list_place = 0
    if seeds.s2575838.attack.Seek(ent_check_door) == True:
        ent_list[ent_list_place] = "Seek"
        ent_list_place += 1
    if seeds.s2575838.attack.Figure(ent_check_door) == True:
        ent_list[ent_list_place] = "Figure"
        ent_list_place += 1
    if seeds.s2575838.attack.Giggle(ent_check_door) == True:
        ent_list[ent_list_place] = "Giggle"
        ent_list_place += 1
    if seeds.s2575838.attack.Gloombats(ent_check_door) == True:
        ent_list[ent_list_place] = "Gloombats"
        ent_list_place += 1
    if seeds.s2575838.attack.Rush(ent_check_door) == True:
        ent_list[ent_list_place] = "Rush"
        ent_list_place += 1
    if seeds.s2575838.attack.Ambush(ent_check_door) == True:
        ent_list[ent_list_place] = "Ambush"
        ent_list_place += 1
    if seeds.s2575838.attack.Eyes(ent_check_door) == True:
        ent_list[ent_list_place] = "Eyes"
        ent_list_place += 1
    if seeds.s2575838.attack.Dupe(ent_check_door) == True:
        ent_list[ent_list_place] = "Dupe"
        ent_list_place += 1
    if seeds.s2575838.attack.Halt(ent_check_door) == True:
        ent_list[ent_list_place] = "Halt"
        ent_list_place += 1
    if seeds.s2575838.attack.Louie(ent_check_door) == True:
        ent_list[ent_list_place] = "Louie"
        ent_list_place += 1
    if seeds.s2575838.attack.Jeff(ent_check_door) == True:
        ent_list[ent_list_place] = "Jeff"
        ent_list_place += 1
    return ent_list

BLACK = (0,0,0)
GRAY = (128,128,128)
WHITE = (255,255,255,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
CYAN = (0  ,255,255)
MAGENTA = (255,0,255)
PURPLE = (150,0,255)
ORANGE = (255,150,0)
unprmt = WHITE
prmt = GRAY
actv = RED
safe = GREEN

xmin=0
ymin=0
xmax=700
ymax=700
xcen=xmax/2
ycen=ymax/2

fps=40
n = 10

screen=py.display.set_mode((xmax,ymax),py.RESIZABLE)
py.display.set_caption("2575838")

button = py.key.get_pressed()

bw = xmax/n
bh = ymax/n

s = 15
o = 1

bx1 = bw * 0
bx2 = bw * 1
bx3 = bw * 2
bx4 = bw * 3
bx5 = bw * 4
bx6 = bw * 5
bx7 = bw * 6
bx8 = bw * 7
bx9 = bw * 8
bx0 = bw * 9

by1 = bh * 0
by2 = bh * 1
by3 = bh * 2
by4 = bh * 3
by5 = bh * 4
by6 = bh * 5
by7 = bh * 6
by8 = bh * 7
by9 = bh * 8
by0 = bh * 9


class box:
    def __init__(self):
        self.rect_val = ()
        self.display_num = ""
        self.door_entity = []
        self.color = WHITE
        self.outline = BLACK


class rooms:
    d101 = box()
    d102 = box()
    d103 = box()
    d104 = box()
    d105 = box()
    d106 = box()
    d107 = box()
    d108 = box()
    d109 = box()
    d110 = box()
    d111 = box()
    d112 = box()
    d113 = box()
    d114 = box()
    d115 = box()
    d116 = box()
    d117 = box()
    d118 = box()
    d119 = box()
    d120 = box()
    d121 = box()
    d122 = box()
    d123 = box()
    d124 = box()
    d125 = box()
    d126 = box()
    d127 = box()
    d128 = box()
    d129 = box()
    d130 = box()
    d131 = box()
    d132 = box()
    d133 = box()
    d134 = box()
    d135 = box()
    d136 = box()
    d137 = box()
    d138 = box()
    d139 = box()
    d140 = box()
    d141 = box()
    d142 = box()
    d143 = box()
    d144 = box()
    d145 = box()
    d146 = box()
    d147 = box()
    d148 = box()
    d149 = box()
    d150 = box()
    d151 = box()
    d152 = box()
    d153 = box()
    d154 = box()
    d155 = box()
    d156 = box()
    d157 = box()
    d158 = box()
    d159 = box()
    d160 = box()
    d161 = box()
    d162 = box()
    d163 = box()
    d164 = box()
    d165 = box()
    d166 = box()
    d167 = box()
    d168 = box()
    d169 = box()
    d170 = box()
    d171 = box()
    d172 = box()
    d173 = box()
    d174 = box()
    d175 = box()
    d176 = box()
    d177 = box()
    d178 = box()
    d179 = box()
    d180 = box()
    d181 = box()
    d182 = box()
    d183 = box()
    d184 = box()
    d185 = box()
    d186 = box()
    d187 = box()
    d188 = box()
    d189 = box()
    d190 = box()
    d191 = box()
    d192 = box()
    d193 = box()
    d194 = box()
    d195 = box()
    d196 = box()
    d197 = box()
    d198 = box()
    d199 = box()
    d200 = box()

bx = None
by = None

(bx,by)
(by2,by)
(by3,by)
(by4,by)
(by5,by)
(by6,by)
(by7,by)
(by8,by)
(by9,by)
(by0,by)

#________________________________________________________________________________________________________________________________
rooms.d101.rect_val = (bx1,by1,bw,bh)
rooms.d102.rect_val = (bx2,by1,bw,bh)
rooms.d103.rect_val = (bx3,by1,bw,bh)
rooms.d104.rect_val = (bx4,by1,bw,bh)
rooms.d105.rect_val = (bx5,by1,bw,bh)
rooms.d106.rect_val = (bx6,by1,bw,bh)
rooms.d107.rect_val = (bx7,by1,bw,bh)
rooms.d108.rect_val = (bx8,by1,bw,bh)
rooms.d109.rect_val = (bx9,by1,bw,bh)
rooms.d110.rect_val = (bx0,by1,bw,bh)
rooms.d111.rect_val = (bx1,by2,bw,bh)
rooms.d112.rect_val = (bx2,by2,bw,bh)
rooms.d113.rect_val = (bx3,by2,bw,bh)
rooms.d114.rect_val = (bx4,by2,bw,bh)
rooms.d115.rect_val = (bx5,by2,bw,bh)
rooms.d116.rect_val = (bx6,by2,bw,bh)
rooms.d117.rect_val = (bx7,by2,bw,bh)
rooms.d118.rect_val = (bx8,by2,bw,bh)
rooms.d119.rect_val = (bx9,by2,bw,bh)
rooms.d120.rect_val = (bx0,by2,bw,bh)
rooms.d121.rect_val = (bx1,by3,bw,bh)
rooms.d122.rect_val = (bx2,by3,bw,bh)
rooms.d123.rect_val = (bx3,by3,bw,bh)
rooms.d124.rect_val = (bx4,by3,bw,bh)
rooms.d125.rect_val = (bx5,by3,bw,bh)
rooms.d126.rect_val = (bx6,by3,bw,bh)
rooms.d127.rect_val = (bx7,by3,bw,bh)
rooms.d128.rect_val = (bx8,by3,bw,bh)
rooms.d129.rect_val = (bx9,by3,bw,bh)
rooms.d130.rect_val = (bx0,by3,bw,bh)
rooms.d131.rect_val = (bx1,by4,bw,bh)
rooms.d132.rect_val = (bx2,by4,bw,bh)
rooms.d133.rect_val = (bx3,by4,bw,bh)
rooms.d134.rect_val = (bx4,by4,bw,bh)
rooms.d135.rect_val = (bx5,by4,bw,bh)
rooms.d136.rect_val = (bx6,by4,bw,bh)
rooms.d137.rect_val = (bx7,by4,bw,bh)
rooms.d138.rect_val = (bx8,by4,bw,bh)
rooms.d139.rect_val = (bx9,by4,bw,bh)
rooms.d140.rect_val = (bx0,by4,bw,bh)
rooms.d141.rect_val = (bx1,by5,bw,bh)
rooms.d142.rect_val = (bx2,by5,bw,bh)
rooms.d143.rect_val = (bx3,by5,bw,bh)
rooms.d144.rect_val = (bx4,by5,bw,bh)
rooms.d145.rect_val = (bx5,by5,bw,bh)
rooms.d146.rect_val = (bx6,by5,bw,bh)
rooms.d147.rect_val = (bx7,by5,bw,bh)
rooms.d148.rect_val = (bx8,by5,bw,bh)
rooms.d149.rect_val = (bx9,by5,bw,bh)
rooms.d150.rect_val = (bx0,by5,bw,bh)
rooms.d151.rect_val = (bx1,by6,bw,bh)
rooms.d152.rect_val = (bx2,by6,bw,bh)
rooms.d153.rect_val = (bx3,by6,bw,bh)
rooms.d154.rect_val = (bx4,by6,bw,bh)
rooms.d155.rect_val = (bx5,by6,bw,bh)
rooms.d156.rect_val = (bx6,by6,bw,bh)
rooms.d157.rect_val = (bx7,by6,bw,bh)
rooms.d158.rect_val = (bx8,by6,bw,bh)
rooms.d159.rect_val = (bx9,by6,bw,bh)
rooms.d160.rect_val = (bx0,by6,bw,bh)
rooms.d161.rect_val = (bx1,by7,bw,bh)
rooms.d162.rect_val = (bx2,by7,bw,bh)
rooms.d163.rect_val = (bx3,by7,bw,bh)
rooms.d164.rect_val = (bx4,by7,bw,bh)
rooms.d165.rect_val = (bx5,by7,bw,bh)
rooms.d166.rect_val = (bx6,by7,bw,bh)
rooms.d167.rect_val = (bx7,by7,bw,bh)
rooms.d168.rect_val = (bx8,by7,bw,bh)
rooms.d169.rect_val = (bx9,by7,bw,bh)
rooms.d170.rect_val = (bx0,by7,bw,bh)
rooms.d171.rect_val = (bx1,by8,bw,bh)
rooms.d172.rect_val = (bx2,by8,bw,bh)
rooms.d173.rect_val = (bx3,by8,bw,bh)
rooms.d174.rect_val = (bx4,by8,bw,bh)
rooms.d175.rect_val = (bx5,by8,bw,bh)
rooms.d176.rect_val = (bx6,by8,bw,bh)
rooms.d177.rect_val = (bx7,by8,bw,bh)
rooms.d178.rect_val = (bx8,by8,bw,bh)
rooms.d179.rect_val = (bx9,by8,bw,bh)
rooms.d180.rect_val = (bx0,by8,bw,bh)
rooms.d181.rect_val = (bx1,by9,bw,bh)
rooms.d182.rect_val = (bx2,by9,bw,bh)
rooms.d183.rect_val = (bx3,by9,bw,bh)
rooms.d184.rect_val = (bx4,by9,bw,bh)
rooms.d185.rect_val = (bx5,by9,bw,bh)
rooms.d186.rect_val = (bx6,by9,bw,bh)
rooms.d187.rect_val = (bx7,by9,bw,bh)
rooms.d188.rect_val = (bx8,by9,bw,bh)
rooms.d189.rect_val = (bx9,by9,bw,bh)
rooms.d190.rect_val = (bx0,by9,bw,bh)
rooms.d191.rect_val = (bx1,by0,bw,bh)
rooms.d192.rect_val = (bx2,by0,bw,bh)
rooms.d193.rect_val = (bx3,by0,bw,bh)
rooms.d194.rect_val = (bx4,by0,bw,bh)
rooms.d195.rect_val = (bx5,by0,bw,bh)
rooms.d196.rect_val = (bx6,by0,bw,bh)
rooms.d197.rect_val = (bx7,by0,bw,bh)
rooms.d198.rect_val = (bx8,by0,bw,bh)
rooms.d199.rect_val = (bx9,by0,bw,bh)
rooms.d200.rect_val = (bx0,by0,bw,bh)

#________________________________________________________________________________________________________________________________

rooms.d101.display_num = "0101"
rooms.d102.display_num = "0102"
rooms.d103.display_num = "0103"
rooms.d104.display_num = "0104"
rooms.d105.display_num = "0105"
rooms.d106.display_num = "0106"
rooms.d107.display_num = "0107"
rooms.d108.display_num = "0108"
rooms.d109.display_num = "0109"
rooms.d110.display_num = "0110"
rooms.d111.display_num = "0111"
rooms.d112.display_num = "0112"
rooms.d113.display_num = "0113"
rooms.d114.display_num = "0114"
rooms.d115.display_num = "0115"
rooms.d116.display_num = "0116"
rooms.d117.display_num = "0117"
rooms.d118.display_num = "0118"
rooms.d119.display_num = "0119"
rooms.d120.display_num = "0120"
rooms.d121.display_num = "0121"
rooms.d122.display_num = "0122"
rooms.d123.display_num = "0123"
rooms.d124.display_num = "0124"
rooms.d125.display_num = "0125"
rooms.d126.display_num = "0126"
rooms.d127.display_num = "0127"
rooms.d128.display_num = "0128"
rooms.d129.display_num = "0129"
rooms.d130.display_num = "0130"
rooms.d131.display_num = "0131"
rooms.d132.display_num = "0132"
rooms.d133.display_num = "0133"
rooms.d134.display_num = "0134"
rooms.d135.display_num = "0135"
rooms.d136.display_num = "0136"
rooms.d137.display_num = "0137"
rooms.d138.display_num = "0138"
rooms.d139.display_num = "0139"
rooms.d140.display_num = "0140"
rooms.d141.display_num = "0141"
rooms.d142.display_num = "0142"
rooms.d143.display_num = "0143"
rooms.d144.display_num = "0144"
rooms.d145.display_num = "0145"
rooms.d146.display_num = "0146"
rooms.d147.display_num = "0147"
rooms.d148.display_num = "0148"
rooms.d149.display_num = "0149"
rooms.d150.display_num = "0150"
rooms.d151.display_num = "0151"
rooms.d152.display_num = "0152"
rooms.d153.display_num = "0153"
rooms.d154.display_num = "0154"
rooms.d155.display_num = "0155"
rooms.d156.display_num = "0156"
rooms.d157.display_num = "0157"
rooms.d158.display_num = "0158"
rooms.d159.display_num = "0159"
rooms.d160.display_num = "0160"
rooms.d161.display_num = "0161"
rooms.d162.display_num = "0162"
rooms.d163.display_num = "0163"
rooms.d164.display_num = "0164"
rooms.d165.display_num = "0165"
rooms.d166.display_num = "0166"
rooms.d167.display_num = "0167"
rooms.d168.display_num = "0168"
rooms.d169.display_num = "0169"
rooms.d170.display_num = "0170"
rooms.d171.display_num = "0171"
rooms.d172.display_num = "0172"
rooms.d173.display_num = "0173"
rooms.d174.display_num = "0174"
rooms.d175.display_num = "0175"
rooms.d176.display_num = "0176"
rooms.d177.display_num = "0177"
rooms.d178.display_num = "0178"
rooms.d179.display_num = "0179"
rooms.d180.display_num = "0180"
rooms.d181.display_num = "0181"
rooms.d182.display_num = "0182"
rooms.d183.display_num = "0183"
rooms.d184.display_num = "0184"
rooms.d185.display_num = "0185"
rooms.d186.display_num = "0186"
rooms.d187.display_num = "0187"
rooms.d188.display_num = "0188"
rooms.d189.display_num = "0189"
rooms.d190.display_num = "0190"
rooms.d191.display_num = "0191"
rooms.d192.display_num = "0192"
rooms.d193.display_num = "0193"
rooms.d194.display_num = "0194"
rooms.d195.display_num = "0195"
rooms.d196.display_num = "0196"
rooms.d197.display_num = "0197"
rooms.d198.display_num = "0198"
rooms.d199.display_num = "0199"
rooms.d200.display_num = "0200"

#________________________________________________________________________________________________________________________________

rooms.d101.door_entity = Entity_Check(101)
rooms.d102.door_entity = Entity_Check(102)
rooms.d103.door_entity = Entity_Check(103)
rooms.d104.door_entity = Entity_Check(104)
rooms.d105.door_entity = Entity_Check(105)
rooms.d106.door_entity = Entity_Check(106)
rooms.d107.door_entity = Entity_Check(107)
rooms.d108.door_entity = Entity_Check(108)
rooms.d109.door_entity = Entity_Check(109)
rooms.d110.door_entity = Entity_Check(110)
rooms.d111.door_entity = Entity_Check(111)
rooms.d112.door_entity = Entity_Check(112)
rooms.d113.door_entity = Entity_Check(113)
rooms.d114.door_entity = Entity_Check(114)
rooms.d115.door_entity = Entity_Check(115)
rooms.d116.door_entity = Entity_Check(116)
rooms.d117.door_entity = Entity_Check(117)
rooms.d118.door_entity = Entity_Check(118)
rooms.d119.door_entity = Entity_Check(119)
rooms.d120.door_entity = Entity_Check(120)
rooms.d121.door_entity = Entity_Check(121)
rooms.d122.door_entity = Entity_Check(122)
rooms.d123.door_entity = Entity_Check(123)
rooms.d124.door_entity = Entity_Check(124)
rooms.d125.door_entity = Entity_Check(125)
rooms.d126.door_entity = Entity_Check(126)
rooms.d127.door_entity = Entity_Check(127)
rooms.d128.door_entity = Entity_Check(128)
rooms.d129.door_entity = Entity_Check(129)
rooms.d130.door_entity = Entity_Check(130)
rooms.d131.door_entity = Entity_Check(131)
rooms.d132.door_entity = Entity_Check(132)
rooms.d133.door_entity = Entity_Check(133)
rooms.d134.door_entity = Entity_Check(134)
rooms.d135.door_entity = Entity_Check(135)
rooms.d136.door_entity = Entity_Check(136)
rooms.d137.door_entity = Entity_Check(137)
rooms.d138.door_entity = Entity_Check(138)
rooms.d139.door_entity = Entity_Check(139)
rooms.d140.door_entity = Entity_Check(140)
rooms.d141.door_entity = Entity_Check(141)
rooms.d142.door_entity = Entity_Check(142)
rooms.d143.door_entity = Entity_Check(143)
rooms.d144.door_entity = Entity_Check(144)
rooms.d145.door_entity = Entity_Check(145)
rooms.d146.door_entity = Entity_Check(146)
rooms.d147.door_entity = Entity_Check(147)
rooms.d148.door_entity = Entity_Check(148)
rooms.d149.door_entity = Entity_Check(149)
rooms.d150.door_entity = Entity_Check(150)
rooms.d151.door_entity = Entity_Check(151)
rooms.d152.door_entity = Entity_Check(152)
rooms.d153.door_entity = Entity_Check(153)
rooms.d154.door_entity = Entity_Check(154)
rooms.d155.door_entity = Entity_Check(155)
rooms.d156.door_entity = Entity_Check(156)
rooms.d157.door_entity = Entity_Check(157)
rooms.d158.door_entity = Entity_Check(158)
rooms.d159.door_entity = Entity_Check(159)
rooms.d160.door_entity = Entity_Check(160)
rooms.d161.door_entity = Entity_Check(161)
rooms.d162.door_entity = Entity_Check(162)
rooms.d163.door_entity = Entity_Check(163)
rooms.d164.door_entity = Entity_Check(164)
rooms.d165.door_entity = Entity_Check(165)
rooms.d166.door_entity = Entity_Check(166)
rooms.d167.door_entity = Entity_Check(167)
rooms.d168.door_entity = Entity_Check(168)
rooms.d169.door_entity = Entity_Check(169)
rooms.d170.door_entity = Entity_Check(170)
rooms.d171.door_entity = Entity_Check(171)
rooms.d172.door_entity = Entity_Check(172)
rooms.d173.door_entity = Entity_Check(173)
rooms.d174.door_entity = Entity_Check(174)
rooms.d175.door_entity = Entity_Check(175)
rooms.d176.door_entity = Entity_Check(176)
rooms.d177.door_entity = Entity_Check(177)
rooms.d178.door_entity = Entity_Check(178)
rooms.d179.door_entity = Entity_Check(179)
rooms.d180.door_entity = Entity_Check(180)
rooms.d181.door_entity = Entity_Check(181)
rooms.d182.door_entity = Entity_Check(182)
rooms.d183.door_entity = Entity_Check(183)
rooms.d184.door_entity = Entity_Check(184)
rooms.d185.door_entity = Entity_Check(185)
rooms.d186.door_entity = Entity_Check(186)
rooms.d187.door_entity = Entity_Check(187)
rooms.d188.door_entity = Entity_Check(188)
rooms.d189.door_entity = Entity_Check(189)
rooms.d190.door_entity = Entity_Check(190)
rooms.d191.door_entity = Entity_Check(191)
rooms.d192.door_entity = Entity_Check(192)
rooms.d193.door_entity = Entity_Check(193)
rooms.d194.door_entity = Entity_Check(194)
rooms.d195.door_entity = Entity_Check(195)
rooms.d196.door_entity = Entity_Check(196)
rooms.d197.door_entity = Entity_Check(197)
rooms.d198.door_entity = Entity_Check(198)
rooms.d199.door_entity = Entity_Check(199)
rooms.d200.door_entity = Entity_Check(200)
#________________________________________________________________________________________________________________________________

mouse_pos = None

rend = py.font.SysFont("Courier New",29)

t101 = rend.render(rooms.d101.display_num, True, BLACK)
t102 = rend.render(rooms.d102.display_num, True, BLACK)
t103 = rend.render(rooms.d103.display_num, True, BLACK)
t104 = rend.render(rooms.d104.display_num, True, BLACK)
t105 = rend.render(rooms.d105.display_num, True, BLACK)
t106 = rend.render(rooms.d106.display_num, True, BLACK)
t107 = rend.render(rooms.d107.display_num, True, BLACK)
t108 = rend.render(rooms.d108.display_num, True, BLACK)
t109 = rend.render(rooms.d109.display_num, True, BLACK)
t110 = rend.render(rooms.d110.display_num, True, BLACK)
t111 = rend.render(rooms.d111.display_num, True, BLACK)
t112 = rend.render(rooms.d112.display_num, True, BLACK)
t113 = rend.render(rooms.d113.display_num, True, BLACK)
t114 = rend.render(rooms.d114.display_num, True, BLACK)
t115 = rend.render(rooms.d115.display_num, True, BLACK)
t116 = rend.render(rooms.d116.display_num, True, BLACK)
t117 = rend.render(rooms.d117.display_num, True, BLACK)
t118 = rend.render(rooms.d118.display_num, True, BLACK)
t119 = rend.render(rooms.d119.display_num, True, BLACK)
t120 = rend.render(rooms.d120.display_num, True, BLACK)
t121 = rend.render(rooms.d121.display_num, True, BLACK)
t122 = rend.render(rooms.d122.display_num, True, BLACK)
t123 = rend.render(rooms.d123.display_num, True, BLACK)
t124 = rend.render(rooms.d124.display_num, True, BLACK)
t125 = rend.render(rooms.d125.display_num, True, BLACK)
t126 = rend.render(rooms.d126.display_num, True, BLACK)
t127 = rend.render(rooms.d127.display_num, True, BLACK)
t128 = rend.render(rooms.d128.display_num, True, BLACK)
t129 = rend.render(rooms.d129.display_num, True, BLACK)
t130 = rend.render(rooms.d130.display_num, True, BLACK)
t131 = rend.render(rooms.d131.display_num, True, BLACK)
t132 = rend.render(rooms.d132.display_num, True, BLACK)
t133 = rend.render(rooms.d133.display_num, True, BLACK)
t134 = rend.render(rooms.d134.display_num, True, BLACK)
t135 = rend.render(rooms.d135.display_num, True, BLACK)
t136 = rend.render(rooms.d136.display_num, True, BLACK)
t137 = rend.render(rooms.d137.display_num, True, BLACK)
t138 = rend.render(rooms.d138.display_num, True, BLACK)
t139 = rend.render(rooms.d139.display_num, True, BLACK)
t140 = rend.render(rooms.d140.display_num, True, BLACK)
t141 = rend.render(rooms.d141.display_num, True, BLACK)
t142 = rend.render(rooms.d142.display_num, True, BLACK)
t143 = rend.render(rooms.d143.display_num, True, BLACK)
t144 = rend.render(rooms.d144.display_num, True, BLACK)
t145 = rend.render(rooms.d145.display_num, True, BLACK)
t146 = rend.render(rooms.d146.display_num, True, BLACK)
t147 = rend.render(rooms.d147.display_num, True, BLACK)
t148 = rend.render(rooms.d148.display_num, True, BLACK)
t149 = rend.render(rooms.d149.display_num, True, BLACK)
t150 = rend.render(rooms.d150.display_num, True, BLACK)
t151 = rend.render(rooms.d151.display_num, True, BLACK)
t152 = rend.render(rooms.d152.display_num, True, BLACK)
t153 = rend.render(rooms.d153.display_num, True, BLACK)
t154 = rend.render(rooms.d154.display_num, True, BLACK)
t155 = rend.render(rooms.d155.display_num, True, BLACK)
t156 = rend.render(rooms.d156.display_num, True, BLACK)
t157 = rend.render(rooms.d157.display_num, True, BLACK)
t158 = rend.render(rooms.d158.display_num, True, BLACK)
t159 = rend.render(rooms.d159.display_num, True, BLACK)
t160 = rend.render(rooms.d160.display_num, True, BLACK)
t161 = rend.render(rooms.d161.display_num, True, BLACK)
t162 = rend.render(rooms.d162.display_num, True, BLACK)
t163 = rend.render(rooms.d163.display_num, True, BLACK)
t164 = rend.render(rooms.d164.display_num, True, BLACK)
t165 = rend.render(rooms.d165.display_num, True, BLACK)
t166 = rend.render(rooms.d166.display_num, True, BLACK)
t167 = rend.render(rooms.d167.display_num, True, BLACK)
t168 = rend.render(rooms.d168.display_num, True, BLACK)
t169 = rend.render(rooms.d169.display_num, True, BLACK)
t170 = rend.render(rooms.d170.display_num, True, BLACK)
t171 = rend.render(rooms.d171.display_num, True, BLACK)
t172 = rend.render(rooms.d172.display_num, True, BLACK)
t173 = rend.render(rooms.d173.display_num, True, BLACK)
t174 = rend.render(rooms.d174.display_num, True, BLACK)
t175 = rend.render(rooms.d175.display_num, True, BLACK)
t176 = rend.render(rooms.d176.display_num, True, BLACK)
t177 = rend.render(rooms.d177.display_num, True, BLACK)
t178 = rend.render(rooms.d178.display_num, True, BLACK)
t179 = rend.render(rooms.d179.display_num, True, BLACK)
t180 = rend.render(rooms.d180.display_num, True, BLACK)
t181 = rend.render(rooms.d181.display_num, True, BLACK)
t182 = rend.render(rooms.d182.display_num, True, BLACK)
t183 = rend.render(rooms.d183.display_num, True, BLACK)
t184 = rend.render(rooms.d184.display_num, True, BLACK)
t185 = rend.render(rooms.d185.display_num, True, BLACK)
t186 = rend.render(rooms.d186.display_num, True, BLACK)
t187 = rend.render(rooms.d187.display_num, True, BLACK)
t188 = rend.render(rooms.d188.display_num, True, BLACK)
t189 = rend.render(rooms.d189.display_num, True, BLACK)
t190 = rend.render(rooms.d190.display_num, True, BLACK)
t191 = rend.render(rooms.d191.display_num, True, BLACK)
t192 = rend.render(rooms.d192.display_num, True, BLACK)
t193 = rend.render(rooms.d193.display_num, True, BLACK)
t194 = rend.render(rooms.d194.display_num, True, BLACK)
t195 = rend.render(rooms.d195.display_num, True, BLACK)
t196 = rend.render(rooms.d196.display_num, True, BLACK)
t197 = rend.render(rooms.d197.display_num, True, BLACK)
t198 = rend.render(rooms.d198.display_num, True, BLACK)
t199 = rend.render(rooms.d199.display_num, True, BLACK)
t200 = rend.render(rooms.d200.display_num, True, BLACK)

table = True
while table:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            sys.exit()
        if event.type == py.KEYDOWN:
            if event.key == py.K_ESCAPE:
                py.quit()
                sys.exit()
    screen.fill(BLACK)

    mouse_pos = py.mouse.get_pos()

    xmax = screen.get_width()
    ymax = screen.get_height()
    xcen=xmax/2
    ycen=ymax/2

    bw = xmax/n
    bh = ymax/n

    bx1 = bw * 0
    bx2 = bw * 1
    bx3 = bw * 2
    bx4 = bw * 3
    bx5 = bw * 4
    bx6 = bw * 5
    bx7 = bw * 6
    bx8 = bw * 7
    bx9 = bw * 8
    bx0 = bw * 9

    by1 = bh * 0
    by2 = bh * 1
    by3 = bh * 2
    by4 = bh * 3
    by5 = bh * 4
    by6 = bh * 5
    by7 = bh * 6
    by8 = bh * 7
    by9 = bh * 8
    by0 = bh * 9

    rooms.d101.rect_val = (bx1,by1,bw,bh)
    rooms.d102.rect_val = (bx2,by1,bw,bh)
    rooms.d103.rect_val = (bx3,by1,bw,bh)
    rooms.d104.rect_val = (bx4,by1,bw,bh)
    rooms.d105.rect_val = (bx5,by1,bw,bh)
    rooms.d106.rect_val = (bx6,by1,bw,bh)
    rooms.d107.rect_val = (bx7,by1,bw,bh)
    rooms.d108.rect_val = (bx8,by1,bw,bh)
    rooms.d109.rect_val = (bx9,by1,bw,bh)
    rooms.d110.rect_val = (bx0,by1,bw,bh)
    rooms.d111.rect_val = (bx1,by2,bw,bh)
    rooms.d112.rect_val = (bx2,by2,bw,bh)
    rooms.d113.rect_val = (bx3,by2,bw,bh)
    rooms.d114.rect_val = (bx4,by2,bw,bh)
    rooms.d115.rect_val = (bx5,by2,bw,bh)
    rooms.d116.rect_val = (bx6,by2,bw,bh)
    rooms.d117.rect_val = (bx7,by2,bw,bh)
    rooms.d118.rect_val = (bx8,by2,bw,bh)
    rooms.d119.rect_val = (bx9,by2,bw,bh)
    rooms.d120.rect_val = (bx0,by2,bw,bh)
    rooms.d121.rect_val = (bx1,by3,bw,bh)
    rooms.d122.rect_val = (bx2,by3,bw,bh)
    rooms.d123.rect_val = (bx3,by3,bw,bh)
    rooms.d124.rect_val = (bx4,by3,bw,bh)
    rooms.d125.rect_val = (bx5,by3,bw,bh)
    rooms.d126.rect_val = (bx6,by3,bw,bh)
    rooms.d127.rect_val = (bx7,by3,bw,bh)
    rooms.d128.rect_val = (bx8,by3,bw,bh)
    rooms.d129.rect_val = (bx9,by3,bw,bh)
    rooms.d130.rect_val = (bx0,by3,bw,bh)
    rooms.d131.rect_val = (bx1,by4,bw,bh)
    rooms.d132.rect_val = (bx2,by4,bw,bh)
    rooms.d133.rect_val = (bx3,by4,bw,bh)
    rooms.d134.rect_val = (bx4,by4,bw,bh)
    rooms.d135.rect_val = (bx5,by4,bw,bh)
    rooms.d136.rect_val = (bx6,by4,bw,bh)
    rooms.d137.rect_val = (bx7,by4,bw,bh)
    rooms.d138.rect_val = (bx8,by4,bw,bh)
    rooms.d139.rect_val = (bx9,by4,bw,bh)
    rooms.d140.rect_val = (bx0,by4,bw,bh)
    rooms.d141.rect_val = (bx1,by5,bw,bh)
    rooms.d142.rect_val = (bx2,by5,bw,bh)
    rooms.d143.rect_val = (bx3,by5,bw,bh)
    rooms.d144.rect_val = (bx4,by5,bw,bh)
    rooms.d145.rect_val = (bx5,by5,bw,bh)
    rooms.d146.rect_val = (bx6,by5,bw,bh)
    rooms.d147.rect_val = (bx7,by5,bw,bh)
    rooms.d148.rect_val = (bx8,by5,bw,bh)
    rooms.d149.rect_val = (bx9,by5,bw,bh)
    rooms.d150.rect_val = (bx0,by5,bw,bh)
    rooms.d151.rect_val = (bx1,by6,bw,bh)
    rooms.d152.rect_val = (bx2,by6,bw,bh)
    rooms.d153.rect_val = (bx3,by6,bw,bh)
    rooms.d154.rect_val = (bx4,by6,bw,bh)
    rooms.d155.rect_val = (bx5,by6,bw,bh)
    rooms.d156.rect_val = (bx6,by6,bw,bh)
    rooms.d157.rect_val = (bx7,by6,bw,bh)
    rooms.d158.rect_val = (bx8,by6,bw,bh)
    rooms.d159.rect_val = (bx9,by6,bw,bh)
    rooms.d160.rect_val = (bx0,by6,bw,bh)
    rooms.d161.rect_val = (bx1,by7,bw,bh)
    rooms.d162.rect_val = (bx2,by7,bw,bh)
    rooms.d163.rect_val = (bx3,by7,bw,bh)
    rooms.d164.rect_val = (bx4,by7,bw,bh)
    rooms.d165.rect_val = (bx5,by7,bw,bh)
    rooms.d166.rect_val = (bx6,by7,bw,bh)
    rooms.d167.rect_val = (bx7,by7,bw,bh)
    rooms.d168.rect_val = (bx8,by7,bw,bh)
    rooms.d169.rect_val = (bx9,by7,bw,bh)
    rooms.d170.rect_val = (bx0,by7,bw,bh)
    rooms.d171.rect_val = (bx1,by8,bw,bh)
    rooms.d172.rect_val = (bx2,by8,bw,bh)
    rooms.d173.rect_val = (bx3,by8,bw,bh)
    rooms.d174.rect_val = (bx4,by8,bw,bh)
    rooms.d175.rect_val = (bx5,by8,bw,bh)
    rooms.d176.rect_val = (bx6,by8,bw,bh)
    rooms.d177.rect_val = (bx7,by8,bw,bh)
    rooms.d178.rect_val = (bx8,by8,bw,bh)
    rooms.d179.rect_val = (bx9,by8,bw,bh)
    rooms.d180.rect_val = (bx0,by8,bw,bh)
    rooms.d181.rect_val = (bx1,by9,bw,bh)
    rooms.d182.rect_val = (bx2,by9,bw,bh)
    rooms.d183.rect_val = (bx3,by9,bw,bh)
    rooms.d184.rect_val = (bx4,by9,bw,bh)
    rooms.d185.rect_val = (bx5,by9,bw,bh)
    rooms.d186.rect_val = (bx6,by9,bw,bh)
    rooms.d187.rect_val = (bx7,by9,bw,bh)
    rooms.d188.rect_val = (bx8,by9,bw,bh)
    rooms.d189.rect_val = (bx9,by9,bw,bh)
    rooms.d190.rect_val = (bx0,by9,bw,bh)
    rooms.d191.rect_val = (bx1,by0,bw,bh)
    rooms.d192.rect_val = (bx2,by0,bw,bh)
    rooms.d193.rect_val = (bx3,by0,bw,bh)
    rooms.d194.rect_val = (bx4,by0,bw,bh)
    rooms.d195.rect_val = (bx5,by0,bw,bh)
    rooms.d196.rect_val = (bx6,by0,bw,bh)
    rooms.d197.rect_val = (bx7,by0,bw,bh)
    rooms.d198.rect_val = (bx8,by0,bw,bh)
    rooms.d199.rect_val = (bx9,by0,bw,bh)
    rooms.d200.rect_val = (bx0,by0,bw,bh)

    r101 = py.draw.rect(screen,rooms.d101.color,rooms.d101.rect_val)
    r102 = py.draw.rect(screen,rooms.d102.color,rooms.d102.rect_val)
    r103 = py.draw.rect(screen,rooms.d103.color,rooms.d103.rect_val)
    r104 = py.draw.rect(screen,rooms.d104.color,rooms.d104.rect_val)
    r105 = py.draw.rect(screen,rooms.d105.color,rooms.d105.rect_val)
    r106 = py.draw.rect(screen,rooms.d106.color,rooms.d106.rect_val)
    r107 = py.draw.rect(screen,rooms.d107.color,rooms.d107.rect_val)
    r108 = py.draw.rect(screen,rooms.d108.color,rooms.d108.rect_val)
    r109 = py.draw.rect(screen,rooms.d109.color,rooms.d109.rect_val)
    r110 = py.draw.rect(screen,rooms.d110.color,rooms.d110.rect_val)
    r111 = py.draw.rect(screen,rooms.d111.color,rooms.d111.rect_val)
    r112 = py.draw.rect(screen,rooms.d112.color,rooms.d112.rect_val)
    r113 = py.draw.rect(screen,rooms.d113.color,rooms.d113.rect_val)
    r114 = py.draw.rect(screen,rooms.d114.color,rooms.d114.rect_val)
    r115 = py.draw.rect(screen,rooms.d115.color,rooms.d115.rect_val)
    r116 = py.draw.rect(screen,rooms.d116.color,rooms.d116.rect_val)
    r117 = py.draw.rect(screen,rooms.d117.color,rooms.d117.rect_val)
    r118 = py.draw.rect(screen,rooms.d118.color,rooms.d118.rect_val)
    r119 = py.draw.rect(screen,rooms.d119.color,rooms.d119.rect_val)
    r120 = py.draw.rect(screen,rooms.d120.color,rooms.d120.rect_val)
    r121 = py.draw.rect(screen,rooms.d121.color,rooms.d121.rect_val)
    r122 = py.draw.rect(screen,rooms.d122.color,rooms.d122.rect_val)
    r123 = py.draw.rect(screen,rooms.d123.color,rooms.d123.rect_val)
    r124 = py.draw.rect(screen,rooms.d124.color,rooms.d124.rect_val)
    r125 = py.draw.rect(screen,rooms.d125.color,rooms.d125.rect_val)
    r126 = py.draw.rect(screen,rooms.d126.color,rooms.d126.rect_val)
    r127 = py.draw.rect(screen,rooms.d127.color,rooms.d127.rect_val)
    r128 = py.draw.rect(screen,rooms.d128.color,rooms.d128.rect_val)
    r129 = py.draw.rect(screen,rooms.d129.color,rooms.d129.rect_val)
    r130 = py.draw.rect(screen,rooms.d130.color,rooms.d130.rect_val)
    r131 = py.draw.rect(screen,rooms.d131.color,rooms.d131.rect_val)
    r132 = py.draw.rect(screen,rooms.d132.color,rooms.d132.rect_val)
    r133 = py.draw.rect(screen,rooms.d133.color,rooms.d133.rect_val)
    r134 = py.draw.rect(screen,rooms.d134.color,rooms.d134.rect_val)
    r135 = py.draw.rect(screen,rooms.d135.color,rooms.d135.rect_val)
    r136 = py.draw.rect(screen,rooms.d136.color,rooms.d136.rect_val)
    r137 = py.draw.rect(screen,rooms.d137.color,rooms.d137.rect_val)
    r138 = py.draw.rect(screen,rooms.d138.color,rooms.d138.rect_val)
    r139 = py.draw.rect(screen,rooms.d139.color,rooms.d139.rect_val)
    r140 = py.draw.rect(screen,rooms.d140.color,rooms.d140.rect_val)
    r141 = py.draw.rect(screen,rooms.d141.color,rooms.d141.rect_val)
    r142 = py.draw.rect(screen,rooms.d142.color,rooms.d142.rect_val)
    r143 = py.draw.rect(screen,rooms.d143.color,rooms.d143.rect_val)
    r144 = py.draw.rect(screen,rooms.d144.color,rooms.d144.rect_val)
    r145 = py.draw.rect(screen,rooms.d145.color,rooms.d145.rect_val)
    r146 = py.draw.rect(screen,rooms.d146.color,rooms.d146.rect_val)
    r147 = py.draw.rect(screen,rooms.d147.color,rooms.d147.rect_val)
    r148 = py.draw.rect(screen,rooms.d148.color,rooms.d148.rect_val)
    r149 = py.draw.rect(screen,rooms.d149.color,rooms.d149.rect_val)
    r150 = py.draw.rect(screen,rooms.d150.color,rooms.d150.rect_val)
    r151 = py.draw.rect(screen,rooms.d151.color,rooms.d151.rect_val)
    r152 = py.draw.rect(screen,rooms.d152.color,rooms.d152.rect_val)
    r153 = py.draw.rect(screen,rooms.d153.color,rooms.d153.rect_val)
    r154 = py.draw.rect(screen,rooms.d154.color,rooms.d154.rect_val)
    r155 = py.draw.rect(screen,rooms.d155.color,rooms.d155.rect_val)
    r156 = py.draw.rect(screen,rooms.d156.color,rooms.d156.rect_val)
    r157 = py.draw.rect(screen,rooms.d157.color,rooms.d157.rect_val)
    r158 = py.draw.rect(screen,rooms.d158.color,rooms.d158.rect_val)
    r159 = py.draw.rect(screen,rooms.d159.color,rooms.d159.rect_val)
    r160 = py.draw.rect(screen,rooms.d160.color,rooms.d160.rect_val)
    r161 = py.draw.rect(screen,rooms.d161.color,rooms.d161.rect_val)
    r162 = py.draw.rect(screen,rooms.d162.color,rooms.d162.rect_val)
    r163 = py.draw.rect(screen,rooms.d163.color,rooms.d163.rect_val)
    r164 = py.draw.rect(screen,rooms.d164.color,rooms.d164.rect_val)
    r165 = py.draw.rect(screen,rooms.d165.color,rooms.d165.rect_val)
    r166 = py.draw.rect(screen,rooms.d166.color,rooms.d166.rect_val)
    r167 = py.draw.rect(screen,rooms.d167.color,rooms.d167.rect_val)
    r168 = py.draw.rect(screen,rooms.d168.color,rooms.d168.rect_val)
    r169 = py.draw.rect(screen,rooms.d169.color,rooms.d169.rect_val)
    r170 = py.draw.rect(screen,rooms.d170.color,rooms.d170.rect_val)
    r171 = py.draw.rect(screen,rooms.d171.color,rooms.d171.rect_val)
    r172 = py.draw.rect(screen,rooms.d172.color,rooms.d172.rect_val)
    r173 = py.draw.rect(screen,rooms.d173.color,rooms.d173.rect_val)
    r174 = py.draw.rect(screen,rooms.d174.color,rooms.d174.rect_val)
    r175 = py.draw.rect(screen,rooms.d175.color,rooms.d175.rect_val)
    r176 = py.draw.rect(screen,rooms.d176.color,rooms.d176.rect_val)
    r177 = py.draw.rect(screen,rooms.d177.color,rooms.d177.rect_val)
    r178 = py.draw.rect(screen,rooms.d178.color,rooms.d178.rect_val)
    r179 = py.draw.rect(screen,rooms.d179.color,rooms.d179.rect_val)
    r180 = py.draw.rect(screen,rooms.d180.color,rooms.d180.rect_val)
    r181 = py.draw.rect(screen,rooms.d181.color,rooms.d181.rect_val)
    r182 = py.draw.rect(screen,rooms.d182.color,rooms.d182.rect_val)
    r183 = py.draw.rect(screen,rooms.d183.color,rooms.d183.rect_val)
    r184 = py.draw.rect(screen,rooms.d184.color,rooms.d184.rect_val)
    r185 = py.draw.rect(screen,rooms.d185.color,rooms.d185.rect_val)
    r186 = py.draw.rect(screen,rooms.d186.color,rooms.d186.rect_val)
    r187 = py.draw.rect(screen,rooms.d187.color,rooms.d187.rect_val)
    r188 = py.draw.rect(screen,rooms.d188.color,rooms.d188.rect_val)
    r189 = py.draw.rect(screen,rooms.d189.color,rooms.d189.rect_val)
    r190 = py.draw.rect(screen,rooms.d190.color,rooms.d190.rect_val)
    r191 = py.draw.rect(screen,rooms.d191.color,rooms.d191.rect_val)
    r192 = py.draw.rect(screen,rooms.d192.color,rooms.d192.rect_val)
    r193 = py.draw.rect(screen,rooms.d193.color,rooms.d193.rect_val)
    r194 = py.draw.rect(screen,rooms.d194.color,rooms.d194.rect_val)
    r195 = py.draw.rect(screen,rooms.d195.color,rooms.d195.rect_val)
    r196 = py.draw.rect(screen,rooms.d196.color,rooms.d196.rect_val)
    r197 = py.draw.rect(screen,rooms.d197.color,rooms.d197.rect_val)
    r198 = py.draw.rect(screen,rooms.d198.color,rooms.d198.rect_val)
    r199 = py.draw.rect(screen,rooms.d199.color,rooms.d199.rect_val)
    r200 = py.draw.rect(screen,rooms.d200.color,rooms.d200.rect_val)

    l101 = py.draw.rect(screen,rooms.d101.outline,rooms.d101.rect_val,o)
    l102 = py.draw.rect(screen,rooms.d102.outline,rooms.d102.rect_val,o)
    l103 = py.draw.rect(screen,rooms.d103.outline,rooms.d103.rect_val,o)
    l104 = py.draw.rect(screen,rooms.d104.outline,rooms.d104.rect_val,o)
    l105 = py.draw.rect(screen,rooms.d105.outline,rooms.d105.rect_val,o)
    l106 = py.draw.rect(screen,rooms.d106.outline,rooms.d106.rect_val,o)
    l107 = py.draw.rect(screen,rooms.d107.outline,rooms.d107.rect_val,o)
    l108 = py.draw.rect(screen,rooms.d108.outline,rooms.d108.rect_val,o)
    l109 = py.draw.rect(screen,rooms.d109.outline,rooms.d109.rect_val,o)
    l110 = py.draw.rect(screen,rooms.d110.outline,rooms.d110.rect_val,o)
    l111 = py.draw.rect(screen,rooms.d111.outline,rooms.d111.rect_val,o)
    l112 = py.draw.rect(screen,rooms.d112.outline,rooms.d112.rect_val,o)
    l113 = py.draw.rect(screen,rooms.d113.outline,rooms.d113.rect_val,o)
    l114 = py.draw.rect(screen,rooms.d114.outline,rooms.d114.rect_val,o)
    l115 = py.draw.rect(screen,rooms.d115.outline,rooms.d115.rect_val,o)
    l116 = py.draw.rect(screen,rooms.d116.outline,rooms.d116.rect_val,o)
    l117 = py.draw.rect(screen,rooms.d117.outline,rooms.d117.rect_val,o)
    l118 = py.draw.rect(screen,rooms.d118.outline,rooms.d118.rect_val,o)
    l119 = py.draw.rect(screen,rooms.d119.outline,rooms.d119.rect_val,o)
    l120 = py.draw.rect(screen,rooms.d120.outline,rooms.d120.rect_val,o)
    l121 = py.draw.rect(screen,rooms.d121.outline,rooms.d121.rect_val,o)
    l122 = py.draw.rect(screen,rooms.d122.outline,rooms.d122.rect_val,o)
    l123 = py.draw.rect(screen,rooms.d123.outline,rooms.d123.rect_val,o)
    l124 = py.draw.rect(screen,rooms.d124.outline,rooms.d124.rect_val,o)
    l125 = py.draw.rect(screen,rooms.d125.outline,rooms.d125.rect_val,o)
    l126 = py.draw.rect(screen,rooms.d126.outline,rooms.d126.rect_val,o)
    l127 = py.draw.rect(screen,rooms.d127.outline,rooms.d127.rect_val,o)
    l128 = py.draw.rect(screen,rooms.d128.outline,rooms.d128.rect_val,o)
    l129 = py.draw.rect(screen,rooms.d129.outline,rooms.d129.rect_val,o)
    l130 = py.draw.rect(screen,rooms.d130.outline,rooms.d130.rect_val,o)
    l131 = py.draw.rect(screen,rooms.d131.outline,rooms.d131.rect_val,o)
    l132 = py.draw.rect(screen,rooms.d132.outline,rooms.d132.rect_val,o)
    l133 = py.draw.rect(screen,rooms.d133.outline,rooms.d133.rect_val,o)
    l134 = py.draw.rect(screen,rooms.d134.outline,rooms.d134.rect_val,o)
    l135 = py.draw.rect(screen,rooms.d135.outline,rooms.d135.rect_val,o)
    l136 = py.draw.rect(screen,rooms.d136.outline,rooms.d136.rect_val,o)
    l137 = py.draw.rect(screen,rooms.d137.outline,rooms.d137.rect_val,o)
    l138 = py.draw.rect(screen,rooms.d138.outline,rooms.d138.rect_val,o)
    l139 = py.draw.rect(screen,rooms.d139.outline,rooms.d139.rect_val,o)
    l140 = py.draw.rect(screen,rooms.d140.outline,rooms.d140.rect_val,o)
    l141 = py.draw.rect(screen,rooms.d141.outline,rooms.d141.rect_val,o)
    l142 = py.draw.rect(screen,rooms.d142.outline,rooms.d142.rect_val,o)
    l143 = py.draw.rect(screen,rooms.d143.outline,rooms.d143.rect_val,o)
    l144 = py.draw.rect(screen,rooms.d144.outline,rooms.d144.rect_val,o)
    l145 = py.draw.rect(screen,rooms.d145.outline,rooms.d145.rect_val,o)
    l146 = py.draw.rect(screen,rooms.d146.outline,rooms.d146.rect_val,o)
    l147 = py.draw.rect(screen,rooms.d147.outline,rooms.d147.rect_val,o)
    l148 = py.draw.rect(screen,rooms.d148.outline,rooms.d148.rect_val,o)
    l149 = py.draw.rect(screen,rooms.d149.outline,rooms.d149.rect_val,o)
    l150 = py.draw.rect(screen,rooms.d150.outline,rooms.d150.rect_val,o)
    l151 = py.draw.rect(screen,rooms.d151.outline,rooms.d151.rect_val,o)
    l152 = py.draw.rect(screen,rooms.d152.outline,rooms.d152.rect_val,o)
    l153 = py.draw.rect(screen,rooms.d153.outline,rooms.d153.rect_val,o)
    l154 = py.draw.rect(screen,rooms.d154.outline,rooms.d154.rect_val,o)
    l155 = py.draw.rect(screen,rooms.d155.outline,rooms.d155.rect_val,o)
    l156 = py.draw.rect(screen,rooms.d156.outline,rooms.d156.rect_val,o)
    l157 = py.draw.rect(screen,rooms.d157.outline,rooms.d157.rect_val,o)
    l158 = py.draw.rect(screen,rooms.d158.outline,rooms.d158.rect_val,o)
    l159 = py.draw.rect(screen,rooms.d159.outline,rooms.d159.rect_val,o)
    l160 = py.draw.rect(screen,rooms.d160.outline,rooms.d160.rect_val,o)
    l161 = py.draw.rect(screen,rooms.d161.outline,rooms.d161.rect_val,o)
    l162 = py.draw.rect(screen,rooms.d162.outline,rooms.d162.rect_val,o)
    l163 = py.draw.rect(screen,rooms.d163.outline,rooms.d163.rect_val,o)
    l164 = py.draw.rect(screen,rooms.d164.outline,rooms.d164.rect_val,o)
    l165 = py.draw.rect(screen,rooms.d165.outline,rooms.d165.rect_val,o)
    l166 = py.draw.rect(screen,rooms.d166.outline,rooms.d166.rect_val,o)
    l167 = py.draw.rect(screen,rooms.d167.outline,rooms.d167.rect_val,o)
    l168 = py.draw.rect(screen,rooms.d168.outline,rooms.d168.rect_val,o)
    l169 = py.draw.rect(screen,rooms.d169.outline,rooms.d169.rect_val,o)
    l170 = py.draw.rect(screen,rooms.d170.outline,rooms.d170.rect_val,o)
    l171 = py.draw.rect(screen,rooms.d171.outline,rooms.d171.rect_val,o)
    l172 = py.draw.rect(screen,rooms.d172.outline,rooms.d172.rect_val,o)
    l173 = py.draw.rect(screen,rooms.d173.outline,rooms.d173.rect_val,o)
    l174 = py.draw.rect(screen,rooms.d174.outline,rooms.d174.rect_val,o)
    l175 = py.draw.rect(screen,rooms.d175.outline,rooms.d175.rect_val,o)
    l176 = py.draw.rect(screen,rooms.d176.outline,rooms.d176.rect_val,o)
    l177 = py.draw.rect(screen,rooms.d177.outline,rooms.d177.rect_val,o)
    l178 = py.draw.rect(screen,rooms.d178.outline,rooms.d178.rect_val,o)
    l179 = py.draw.rect(screen,rooms.d179.outline,rooms.d179.rect_val,o)
    l180 = py.draw.rect(screen,rooms.d180.outline,rooms.d180.rect_val,o)
    l181 = py.draw.rect(screen,rooms.d181.outline,rooms.d181.rect_val,o)
    l182 = py.draw.rect(screen,rooms.d182.outline,rooms.d182.rect_val,o)
    l183 = py.draw.rect(screen,rooms.d183.outline,rooms.d183.rect_val,o)
    l184 = py.draw.rect(screen,rooms.d184.outline,rooms.d184.rect_val,o)
    l185 = py.draw.rect(screen,rooms.d185.outline,rooms.d185.rect_val,o)
    l186 = py.draw.rect(screen,rooms.d186.outline,rooms.d186.rect_val,o)
    l187 = py.draw.rect(screen,rooms.d187.outline,rooms.d187.rect_val,o)
    l188 = py.draw.rect(screen,rooms.d188.outline,rooms.d188.rect_val,o)
    l189 = py.draw.rect(screen,rooms.d189.outline,rooms.d189.rect_val,o)
    l190 = py.draw.rect(screen,rooms.d190.outline,rooms.d190.rect_val,o)
    l191 = py.draw.rect(screen,rooms.d191.outline,rooms.d191.rect_val,o)
    l192 = py.draw.rect(screen,rooms.d192.outline,rooms.d192.rect_val,o)
    l193 = py.draw.rect(screen,rooms.d193.outline,rooms.d193.rect_val,o)
    l194 = py.draw.rect(screen,rooms.d194.outline,rooms.d194.rect_val,o)
    l195 = py.draw.rect(screen,rooms.d195.outline,rooms.d195.rect_val,o)
    l196 = py.draw.rect(screen,rooms.d196.outline,rooms.d196.rect_val,o)
    l197 = py.draw.rect(screen,rooms.d197.outline,rooms.d197.rect_val,o)
    l198 = py.draw.rect(screen,rooms.d198.outline,rooms.d198.rect_val,o)
    l199 = py.draw.rect(screen,rooms.d199.outline,rooms.d199.rect_val,o)
    l200 = py.draw.rect(screen,rooms.d200.outline,rooms.d200.rect_val,o)

    screen.blit(t101,((rooms.d101.rect_val[0]),(rooms.d101.rect_val[1])+s))
    screen.blit(t102,((rooms.d102.rect_val[0]),(rooms.d102.rect_val[1])+s))
    screen.blit(t103,((rooms.d103.rect_val[0]),(rooms.d103.rect_val[1])+s))
    screen.blit(t104,((rooms.d104.rect_val[0]),(rooms.d104.rect_val[1])+s))
    screen.blit(t105,((rooms.d105.rect_val[0]),(rooms.d105.rect_val[1])+s))
    screen.blit(t106,((rooms.d106.rect_val[0]),(rooms.d106.rect_val[1])+s))
    screen.blit(t107,((rooms.d107.rect_val[0]),(rooms.d107.rect_val[1])+s))
    screen.blit(t108,((rooms.d108.rect_val[0]),(rooms.d108.rect_val[1])+s))
    screen.blit(t109,((rooms.d109.rect_val[0]),(rooms.d109.rect_val[1])+s))
    screen.blit(t110,((rooms.d110.rect_val[0]),(rooms.d110.rect_val[1])+s))
    screen.blit(t111,((rooms.d111.rect_val[0]),(rooms.d111.rect_val[1])+s))
    screen.blit(t112,((rooms.d112.rect_val[0]),(rooms.d112.rect_val[1])+s))
    screen.blit(t113,((rooms.d113.rect_val[0]),(rooms.d113.rect_val[1])+s))
    screen.blit(t114,((rooms.d114.rect_val[0]),(rooms.d114.rect_val[1])+s))
    screen.blit(t115,((rooms.d115.rect_val[0]),(rooms.d115.rect_val[1])+s))
    screen.blit(t116,((rooms.d116.rect_val[0]),(rooms.d116.rect_val[1])+s))
    screen.blit(t117,((rooms.d117.rect_val[0]),(rooms.d117.rect_val[1])+s))
    screen.blit(t118,((rooms.d118.rect_val[0]),(rooms.d118.rect_val[1])+s))
    screen.blit(t119,((rooms.d119.rect_val[0]),(rooms.d119.rect_val[1])+s))
    screen.blit(t120,((rooms.d120.rect_val[0]),(rooms.d120.rect_val[1])+s))
    screen.blit(t121,((rooms.d121.rect_val[0]),(rooms.d121.rect_val[1])+s))
    screen.blit(t122,((rooms.d122.rect_val[0]),(rooms.d122.rect_val[1])+s))
    screen.blit(t123,((rooms.d123.rect_val[0]),(rooms.d123.rect_val[1])+s))
    screen.blit(t124,((rooms.d124.rect_val[0]),(rooms.d124.rect_val[1])+s))
    screen.blit(t125,((rooms.d125.rect_val[0]),(rooms.d125.rect_val[1])+s))
    screen.blit(t126,((rooms.d126.rect_val[0]),(rooms.d126.rect_val[1])+s))
    screen.blit(t127,((rooms.d127.rect_val[0]),(rooms.d127.rect_val[1])+s))
    screen.blit(t128,((rooms.d128.rect_val[0]),(rooms.d128.rect_val[1])+s))
    screen.blit(t129,((rooms.d129.rect_val[0]),(rooms.d129.rect_val[1])+s))
    screen.blit(t130,((rooms.d130.rect_val[0]),(rooms.d130.rect_val[1])+s))
    screen.blit(t131,((rooms.d131.rect_val[0]),(rooms.d131.rect_val[1])+s))
    screen.blit(t132,((rooms.d132.rect_val[0]),(rooms.d132.rect_val[1])+s))
    screen.blit(t133,((rooms.d133.rect_val[0]),(rooms.d133.rect_val[1])+s))
    screen.blit(t134,((rooms.d134.rect_val[0]),(rooms.d134.rect_val[1])+s))
    screen.blit(t135,((rooms.d135.rect_val[0]),(rooms.d135.rect_val[1])+s))
    screen.blit(t136,((rooms.d136.rect_val[0]),(rooms.d136.rect_val[1])+s))
    screen.blit(t137,((rooms.d137.rect_val[0]),(rooms.d137.rect_val[1])+s))
    screen.blit(t138,((rooms.d138.rect_val[0]),(rooms.d138.rect_val[1])+s))
    screen.blit(t139,((rooms.d139.rect_val[0]),(rooms.d139.rect_val[1])+s))
    screen.blit(t140,((rooms.d140.rect_val[0]),(rooms.d140.rect_val[1])+s))
    screen.blit(t141,((rooms.d141.rect_val[0]),(rooms.d141.rect_val[1])+s))
    screen.blit(t142,((rooms.d142.rect_val[0]),(rooms.d142.rect_val[1])+s))
    screen.blit(t143,((rooms.d143.rect_val[0]),(rooms.d143.rect_val[1])+s))
    screen.blit(t144,((rooms.d144.rect_val[0]),(rooms.d144.rect_val[1])+s))
    screen.blit(t145,((rooms.d145.rect_val[0]),(rooms.d145.rect_val[1])+s))
    screen.blit(t146,((rooms.d146.rect_val[0]),(rooms.d146.rect_val[1])+s))
    screen.blit(t147,((rooms.d147.rect_val[0]),(rooms.d147.rect_val[1])+s))
    screen.blit(t148,((rooms.d148.rect_val[0]),(rooms.d148.rect_val[1])+s))
    screen.blit(t149,((rooms.d149.rect_val[0]),(rooms.d149.rect_val[1])+s))
    screen.blit(t150,((rooms.d150.rect_val[0]),(rooms.d150.rect_val[1])+s))
    screen.blit(t151,((rooms.d151.rect_val[0]),(rooms.d151.rect_val[1])+s))
    screen.blit(t152,((rooms.d152.rect_val[0]),(rooms.d152.rect_val[1])+s))
    screen.blit(t153,((rooms.d153.rect_val[0]),(rooms.d153.rect_val[1])+s))
    screen.blit(t154,((rooms.d154.rect_val[0]),(rooms.d154.rect_val[1])+s))
    screen.blit(t155,((rooms.d155.rect_val[0]),(rooms.d155.rect_val[1])+s))
    screen.blit(t156,((rooms.d156.rect_val[0]),(rooms.d156.rect_val[1])+s))
    screen.blit(t157,((rooms.d157.rect_val[0]),(rooms.d157.rect_val[1])+s))
    screen.blit(t158,((rooms.d158.rect_val[0]),(rooms.d158.rect_val[1])+s))
    screen.blit(t159,((rooms.d159.rect_val[0]),(rooms.d159.rect_val[1])+s))
    screen.blit(t160,((rooms.d160.rect_val[0]),(rooms.d160.rect_val[1])+s))
    screen.blit(t161,((rooms.d161.rect_val[0]),(rooms.d161.rect_val[1])+s))
    screen.blit(t162,((rooms.d162.rect_val[0]),(rooms.d162.rect_val[1])+s))
    screen.blit(t163,((rooms.d163.rect_val[0]),(rooms.d163.rect_val[1])+s))
    screen.blit(t164,((rooms.d164.rect_val[0]),(rooms.d164.rect_val[1])+s))
    screen.blit(t165,((rooms.d165.rect_val[0]),(rooms.d165.rect_val[1])+s))
    screen.blit(t166,((rooms.d166.rect_val[0]),(rooms.d166.rect_val[1])+s))
    screen.blit(t167,((rooms.d167.rect_val[0]),(rooms.d167.rect_val[1])+s))
    screen.blit(t168,((rooms.d168.rect_val[0]),(rooms.d168.rect_val[1])+s))
    screen.blit(t169,((rooms.d169.rect_val[0]),(rooms.d169.rect_val[1])+s))
    screen.blit(t170,((rooms.d170.rect_val[0]),(rooms.d170.rect_val[1])+s))
    screen.blit(t171,((rooms.d171.rect_val[0]),(rooms.d171.rect_val[1])+s))
    screen.blit(t172,((rooms.d172.rect_val[0]),(rooms.d172.rect_val[1])+s))
    screen.blit(t173,((rooms.d173.rect_val[0]),(rooms.d173.rect_val[1])+s))
    screen.blit(t174,((rooms.d174.rect_val[0]),(rooms.d174.rect_val[1])+s))
    screen.blit(t175,((rooms.d175.rect_val[0]),(rooms.d175.rect_val[1])+s))
    screen.blit(t176,((rooms.d176.rect_val[0]),(rooms.d176.rect_val[1])+s))
    screen.blit(t177,((rooms.d177.rect_val[0]),(rooms.d177.rect_val[1])+s))
    screen.blit(t178,((rooms.d178.rect_val[0]),(rooms.d178.rect_val[1])+s))
    screen.blit(t179,((rooms.d179.rect_val[0]),(rooms.d179.rect_val[1])+s))
    screen.blit(t180,((rooms.d180.rect_val[0]),(rooms.d180.rect_val[1])+s))
    screen.blit(t181,((rooms.d181.rect_val[0]),(rooms.d181.rect_val[1])+s))
    screen.blit(t182,((rooms.d182.rect_val[0]),(rooms.d182.rect_val[1])+s))
    screen.blit(t183,((rooms.d183.rect_val[0]),(rooms.d183.rect_val[1])+s))
    screen.blit(t184,((rooms.d184.rect_val[0]),(rooms.d184.rect_val[1])+s))
    screen.blit(t185,((rooms.d185.rect_val[0]),(rooms.d185.rect_val[1])+s))
    screen.blit(t186,((rooms.d186.rect_val[0]),(rooms.d186.rect_val[1])+s))
    screen.blit(t187,((rooms.d187.rect_val[0]),(rooms.d187.rect_val[1])+s))
    screen.blit(t188,((rooms.d188.rect_val[0]),(rooms.d188.rect_val[1])+s))
    screen.blit(t189,((rooms.d189.rect_val[0]),(rooms.d189.rect_val[1])+s))
    screen.blit(t190,((rooms.d190.rect_val[0]),(rooms.d190.rect_val[1])+s))
    screen.blit(t191,((rooms.d191.rect_val[0]),(rooms.d191.rect_val[1])+s))
    screen.blit(t192,((rooms.d192.rect_val[0]),(rooms.d192.rect_val[1])+s))
    screen.blit(t193,((rooms.d193.rect_val[0]),(rooms.d193.rect_val[1])+s))
    screen.blit(t194,((rooms.d194.rect_val[0]),(rooms.d194.rect_val[1])+s))
    screen.blit(t195,((rooms.d195.rect_val[0]),(rooms.d195.rect_val[1])+s))
    screen.blit(t196,((rooms.d196.rect_val[0]),(rooms.d196.rect_val[1])+s))
    screen.blit(t197,((rooms.d197.rect_val[0]),(rooms.d197.rect_val[1])+s))
    screen.blit(t198,((rooms.d198.rect_val[0]),(rooms.d198.rect_val[1])+s))
    screen.blit(t199,((rooms.d199.rect_val[0]),(rooms.d199.rect_val[1])+s))
    screen.blit(t200,((rooms.d200.rect_val[0]),(rooms.d200.rect_val[1])+s))

    if r101.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d101.door_entity == []:
            rooms.d101.color = prmt
        if rooms.d101.door_entity != []:
            rooms.d101.color = actv
        if rooms.d101.door_entity == ['Louie'] or rooms.d101.door_entity == ['Jeff']:
            rooms.d101.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d101.door_entity)
    if r101.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d101.color = unprmt
    if r102.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d102.door_entity == []:
            rooms.d102.color = prmt
        if rooms.d102.door_entity != []:
            rooms.d102.color = actv
        if rooms.d102.door_entity == ['Louie'] or rooms.d102.door_entity == ['Jeff']:
            rooms.d102.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d102.door_entity)
    if r102.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d102.color = unprmt
    if r103.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d103.door_entity == []:
            rooms.d103.color = prmt
        if rooms.d103.door_entity != []:
            rooms.d103.color = actv
        if rooms.d103.door_entity == ['Louie'] or rooms.d103.door_entity == ['Jeff']:
            rooms.d103.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d103.door_entity)
    if r103.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d103.color = unprmt
    if r104.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d104.door_entity == []:
            rooms.d104.color = prmt
        if rooms.d104.door_entity != []:
            rooms.d104.color = actv
        if rooms.d104.door_entity == ['Louie'] or rooms.d104.door_entity == ['Jeff']:
            rooms.d104.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d104.door_entity)
    if r104.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d104.color = unprmt
    if r105.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d105.door_entity == []:
            rooms.d105.color = prmt
        if rooms.d105.door_entity != []:
            rooms.d105.color = actv
        if rooms.d105.door_entity == ['Louie'] or rooms.d105.door_entity == ['Jeff']:
            rooms.d105.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d105.door_entity)
    if r105.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d105.color = unprmt
    if r106.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d106.door_entity == []:
            rooms.d106.color = prmt
        if rooms.d106.door_entity != []:
            rooms.d106.color = actv
        if rooms.d106.door_entity == ['Louie'] or rooms.d106.door_entity == ['Jeff']:
            rooms.d106.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d106.door_entity)
    if r106.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d106.color = unprmt
    if r107.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d107.door_entity == []:
            rooms.d107.color = prmt
        if rooms.d107.door_entity != []:
            rooms.d107.color = actv
        if rooms.d107.door_entity == ['Louie'] or rooms.d107.door_entity == ['Jeff']:
            rooms.d107.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d107.door_entity)
    if r107.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d107.color = unprmt
    if r108.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d108.door_entity == []:
            rooms.d108.color = prmt
        if rooms.d108.door_entity != []:
            rooms.d108.color = actv
        if rooms.d108.door_entity == ['Louie'] or rooms.d108.door_entity == ['Jeff']:
            rooms.d108.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d108.door_entity)
    if r108.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d108.color = unprmt
    if r109.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d109.door_entity == []:
            rooms.d109.color = prmt
        if rooms.d109.door_entity != []:
            rooms.d109.color = actv
        if rooms.d109.door_entity == ['Louie'] or rooms.d109.door_entity == ['Jeff']:
            rooms.d109.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d109.door_entity)
    if r109.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d109.color = unprmt
    if r110.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d110.door_entity == []:
            rooms.d110.color = prmt
        if rooms.d110.door_entity != []:
            rooms.d110.color = actv
        if rooms.d110.door_entity == ['Louie'] or rooms.d110.door_entity == ['Jeff']:
            rooms.d110.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d110.door_entity)
    if r110.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d110.color = unprmt
    if r111.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d111.door_entity == []:
            rooms.d111.color = prmt
        if rooms.d111.door_entity != []:
            rooms.d111.color = actv
        if rooms.d111.door_entity == ['Louie'] or rooms.d111.door_entity == ['Jeff']:
            rooms.d111.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d111.door_entity)
    if r111.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d111.color = unprmt
    if r112.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d112.door_entity == []:
            rooms.d112.color = prmt
        if rooms.d112.door_entity != []:
            rooms.d112.color = actv
        if rooms.d112.door_entity == ['Louie'] or rooms.d112.door_entity == ['Jeff']:
            rooms.d112.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d112.door_entity)
    if r112.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d112.color = unprmt
    if r113.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d113.door_entity == []:
            rooms.d113.color = prmt
        if rooms.d113.door_entity != []:
            rooms.d113.color = actv
        if rooms.d113.door_entity == ['Louie'] or rooms.d113.door_entity == ['Jeff']:
            rooms.d113.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d113.door_entity)
    if r113.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d113.color = unprmt
    if r114.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d114.door_entity == []:
            rooms.d114.color = prmt
        if rooms.d114.door_entity != []:
            rooms.d114.color = actv
        if rooms.d114.door_entity == ['Louie'] or rooms.d114.door_entity == ['Jeff']:
            rooms.d114.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d114.door_entity)
    if r114.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d114.color = unprmt
    if r115.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d115.door_entity == []:
            rooms.d115.color = prmt
        if rooms.d115.door_entity != []:
            rooms.d115.color = actv
        if rooms.d115.door_entity == ['Louie'] or rooms.d115.door_entity == ['Jeff']:
            rooms.d115.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d115.door_entity)
    if r115.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d115.color = unprmt
    if r116.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d116.door_entity == []:
            rooms.d116.color = prmt
        if rooms.d116.door_entity != []:
            rooms.d116.color = actv
        if rooms.d116.door_entity == ['Louie'] or rooms.d116.door_entity == ['Jeff']:
            rooms.d116.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d116.door_entity)
    if r116.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d116.color = unprmt
    if r117.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d117.door_entity == []:
            rooms.d117.color = prmt
        if rooms.d117.door_entity != []:
            rooms.d117.color = actv
        if rooms.d117.door_entity == ['Louie'] or rooms.d117.door_entity == ['Jeff']:
            rooms.d117.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d117.door_entity)
    if r117.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d117.color = unprmt
    if r118.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d118.door_entity == []:
            rooms.d118.color = prmt
        if rooms.d118.door_entity != []:
            rooms.d118.color = actv
        if rooms.d118.door_entity == ['Louie'] or rooms.d118.door_entity == ['Jeff']:
            rooms.d118.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d118.door_entity)
    if r118.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d118.color = unprmt
    if r119.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d119.door_entity == []:
            rooms.d119.color = prmt
        if rooms.d119.door_entity != []:
            rooms.d119.color = actv
        if rooms.d119.door_entity == ['Louie'] or rooms.d119.door_entity == ['Jeff']:
            rooms.d119.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d119.door_entity)
    if r119.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d119.color = unprmt
    if r120.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d120.door_entity == []:
            rooms.d120.color = prmt
        if rooms.d120.door_entity != []:
            rooms.d120.color = actv
        if rooms.d120.door_entity == ['Louie'] or rooms.d120.door_entity == ['Jeff']:
            rooms.d120.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d120.door_entity)
    if r120.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d120.color = unprmt
    if r121.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d121.door_entity == []:
            rooms.d121.color = prmt
        if rooms.d121.door_entity != []:
            rooms.d121.color = actv
        if rooms.d121.door_entity == ['Louie'] or rooms.d121.door_entity == ['Jeff']:
            rooms.d121.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d121.door_entity)
    if r121.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d121.color = unprmt
    if r122.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d122.door_entity == []:
            rooms.d122.color = prmt
        if rooms.d122.door_entity != []:
            rooms.d122.color = actv
        if rooms.d122.door_entity == ['Louie'] or rooms.d122.door_entity == ['Jeff']:
            rooms.d122.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d122.door_entity)
    if r122.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d122.color = unprmt
    if r123.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d123.door_entity == []:
            rooms.d123.color = prmt
        if rooms.d123.door_entity != []:
            rooms.d123.color = actv
        if rooms.d123.door_entity == ['Louie'] or rooms.d123.door_entity == ['Jeff']:
            rooms.d123.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d123.door_entity)
    if r123.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d123.color = unprmt
    if r124.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d124.door_entity == []:
            rooms.d124.color = prmt
        if rooms.d124.door_entity != []:
            rooms.d124.color = actv
        if rooms.d124.door_entity == ['Louie'] or rooms.d124.door_entity == ['Jeff']:
            rooms.d124.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d124.door_entity)
    if r124.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d124.color = unprmt
    if r125.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d125.door_entity == []:
            rooms.d125.color = prmt
        if rooms.d125.door_entity != []:
            rooms.d125.color = actv
        if rooms.d125.door_entity == ['Louie'] or rooms.d125.door_entity == ['Jeff']:
            rooms.d125.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d125.door_entity)
    if r125.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d125.color = unprmt
    if r126.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d126.door_entity == []:
            rooms.d126.color = prmt
        if rooms.d126.door_entity != []:
            rooms.d126.color = actv
        if rooms.d126.door_entity == ['Louie'] or rooms.d126.door_entity == ['Jeff']:
            rooms.d126.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d126.door_entity)
    if r126.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d126.color = unprmt
    if r127.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d127.door_entity == []:
            rooms.d127.color = prmt
        if rooms.d127.door_entity != []:
            rooms.d127.color = actv
        if rooms.d127.door_entity == ['Louie'] or rooms.d127.door_entity == ['Jeff']:
            rooms.d127.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d127.door_entity)
    if r127.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d127.color = unprmt
    if r128.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d128.door_entity == []:
            rooms.d128.color = prmt
        if rooms.d128.door_entity != []:
            rooms.d128.color = actv
        if rooms.d128.door_entity == ['Louie'] or rooms.d128.door_entity == ['Jeff']:
            rooms.d128.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d128.door_entity)
    if r128.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d128.color = unprmt
    if r129.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d129.door_entity == []:
            rooms.d129.color = prmt
        if rooms.d129.door_entity != []:
            rooms.d129.color = actv
        if rooms.d129.door_entity == ['Louie'] or rooms.d129.door_entity == ['Jeff']:
            rooms.d129.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d129.door_entity)
    if r129.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d129.color = unprmt
    if r130.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d130.door_entity == []:
            rooms.d130.color = prmt
        if rooms.d130.door_entity != []:
            rooms.d130.color = actv
        if rooms.d130.door_entity == ['Louie'] or rooms.d130.door_entity == ['Jeff']:
            rooms.d130.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d130.door_entity)
    if r130.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d130.color = unprmt
    if r131.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d131.door_entity == []:
            rooms.d131.color = prmt
        if rooms.d131.door_entity != []:
            rooms.d131.color = actv
        if rooms.d131.door_entity == ['Louie'] or rooms.d131.door_entity == ['Jeff']:
            rooms.d131.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d131.door_entity)
    if r131.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d131.color = unprmt
    if r132.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d132.door_entity == []:
            rooms.d132.color = prmt
        if rooms.d132.door_entity != []:
            rooms.d132.color = actv
        if rooms.d132.door_entity == ['Louie'] or rooms.d132.door_entity == ['Jeff']:
            rooms.d132.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d132.door_entity)
    if r132.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d132.color = unprmt
    if r133.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d133.door_entity == []:
            rooms.d133.color = prmt
        if rooms.d133.door_entity != []:
            rooms.d133.color = actv
        if rooms.d133.door_entity == ['Louie'] or rooms.d133.door_entity == ['Jeff']:
            rooms.d133.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d133.door_entity)
    if r133.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d133.color = unprmt
    if r134.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d134.door_entity == []:
            rooms.d134.color = prmt
        if rooms.d134.door_entity != []:
            rooms.d134.color = actv
        if rooms.d134.door_entity == ['Louie'] or rooms.d134.door_entity == ['Jeff']:
            rooms.d134.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d134.door_entity)
    if r134.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d134.color = unprmt
    if r135.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d135.door_entity == []:
            rooms.d135.color = prmt
        if rooms.d135.door_entity != []:
            rooms.d135.color = actv
        if rooms.d135.door_entity == ['Louie'] or rooms.d135.door_entity == ['Jeff']:
            rooms.d135.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d135.door_entity)
    if r135.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d135.color = unprmt
    if r136.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d136.door_entity == []:
            rooms.d136.color = prmt
        if rooms.d136.door_entity != []:
            rooms.d136.color = actv
        if rooms.d136.door_entity == ['Louie'] or rooms.d136.door_entity == ['Jeff']:
            rooms.d136.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d136.door_entity)
    if r136.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d136.color = unprmt
    if r137.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d137.door_entity == []:
            rooms.d137.color = prmt
        if rooms.d137.door_entity != []:
            rooms.d137.color = actv
        if rooms.d137.door_entity == ['Louie'] or rooms.d137.door_entity == ['Jeff']:
            rooms.d137.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d137.door_entity)
    if r137.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d137.color = unprmt
    if r138.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d138.door_entity == []:
            rooms.d138.color = prmt
        if rooms.d138.door_entity != []:
            rooms.d138.color = actv
        if rooms.d138.door_entity == ['Louie'] or rooms.d138.door_entity == ['Jeff']:
            rooms.d138.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d138.door_entity)
    if r138.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d138.color = unprmt
    if r139.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d139.door_entity == []:
            rooms.d139.color = prmt
        if rooms.d139.door_entity != []:
            rooms.d139.color = actv
        if rooms.d139.door_entity == ['Louie'] or rooms.d139.door_entity == ['Jeff']:
            rooms.d139.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d139.door_entity)
    if r139.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d139.color = unprmt
    if r140.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d140.door_entity == []:
            rooms.d140.color = prmt
        if rooms.d140.door_entity != []:
            rooms.d140.color = actv
        if rooms.d140.door_entity == ['Louie'] or rooms.d140.door_entity == ['Jeff']:
            rooms.d140.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d140.door_entity)
    if r140.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d140.color = unprmt
    if r141.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d141.door_entity == []:
            rooms.d141.color = prmt
        if rooms.d141.door_entity != []:
            rooms.d141.color = actv
        if rooms.d141.door_entity == ['Louie'] or rooms.d141.door_entity == ['Jeff']:
            rooms.d141.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d141.door_entity)
    if r141.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d141.color = unprmt
    if r142.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d142.door_entity == []:
            rooms.d142.color = prmt
        if rooms.d142.door_entity != []:
            rooms.d142.color = actv
        if rooms.d142.door_entity == ['Louie'] or rooms.d142.door_entity == ['Jeff']:
            rooms.d142.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d142.door_entity)
    if r142.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d142.color = unprmt
    if r143.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d143.door_entity == []:
            rooms.d143.color = prmt
        if rooms.d143.door_entity != []:
            rooms.d143.color = actv
        if rooms.d143.door_entity == ['Louie'] or rooms.d143.door_entity == ['Jeff']:
            rooms.d143.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d143.door_entity)
    if r143.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d143.color = unprmt
    if r144.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d144.door_entity == []:
            rooms.d144.color = prmt
        if rooms.d144.door_entity != []:
            rooms.d144.color = actv
        if rooms.d144.door_entity == ['Louie'] or rooms.d144.door_entity == ['Jeff']:
            rooms.d144.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d144.door_entity)
    if r144.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d144.color = unprmt
    if r145.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d145.door_entity == []:
            rooms.d145.color = prmt
        if rooms.d145.door_entity != []:
            rooms.d145.color = actv
        if rooms.d145.door_entity == ['Louie'] or rooms.d145.door_entity == ['Jeff']:
            rooms.d145.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d145.door_entity)
    if r145.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d145.color = unprmt
    if r146.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d146.door_entity == []:
            rooms.d146.color = prmt
        if rooms.d146.door_entity != []:
            rooms.d146.color = actv
        if rooms.d146.door_entity == ['Louie'] or rooms.d146.door_entity == ['Jeff']:
            rooms.d146.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d146.door_entity)
    if r146.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d146.color = unprmt
    if r147.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d147.door_entity == []:
            rooms.d147.color = prmt
        if rooms.d147.door_entity != []:
            rooms.d147.color = actv
        if rooms.d147.door_entity == ['Louie'] or rooms.d147.door_entity == ['Jeff']:
            rooms.d147.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d147.door_entity)
    if r147.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d147.color = unprmt
    if r148.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d148.door_entity == []:
            rooms.d148.color = prmt
        if rooms.d148.door_entity != []:
            rooms.d148.color = actv
        if rooms.d148.door_entity == ['Louie'] or rooms.d148.door_entity == ['Jeff']:
            rooms.d148.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d148.door_entity)
    if r148.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d148.color = unprmt
    if r149.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d149.door_entity == []:
            rooms.d149.color = prmt
        if rooms.d149.door_entity != []:
            rooms.d149.color = actv
        if rooms.d149.door_entity == ['Louie'] or rooms.d149.door_entity == ['Jeff']:
            rooms.d149.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d149.door_entity)
    if r149.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d149.color = unprmt
    if r150.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d150.door_entity == []:
            rooms.d150.color = prmt
        if rooms.d150.door_entity != []:
            rooms.d150.color = actv
        if rooms.d150.door_entity == ['Louie'] or rooms.d150.door_entity == ['Jeff']:
            rooms.d150.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d150.door_entity)
    if r150.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d150.color = unprmt
    if r151.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d151.door_entity == []:
            rooms.d151.color = prmt
        if rooms.d151.door_entity != []:
            rooms.d151.color = actv
        if rooms.d151.door_entity == ['Louie'] or rooms.d151.door_entity == ['Jeff']:
            rooms.d151.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d151.door_entity)
    if r151.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d151.color = unprmt
    if r152.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d152.door_entity == []:
            rooms.d152.color = prmt
        if rooms.d152.door_entity != []:
            rooms.d152.color = actv
        if rooms.d152.door_entity == ['Louie'] or rooms.d152.door_entity == ['Jeff']:
            rooms.d152.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d152.door_entity)
    if r152.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d152.color = unprmt
    if r153.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d153.door_entity == []:
            rooms.d153.color = prmt
        if rooms.d153.door_entity != []:
            rooms.d153.color = actv
        if rooms.d153.door_entity == ['Louie'] or rooms.d153.door_entity == ['Jeff']:
            rooms.d153.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d153.door_entity)
    if r153.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d153.color = unprmt
    if r154.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d154.door_entity == []:
            rooms.d154.color = prmt
        if rooms.d154.door_entity != []:
            rooms.d154.color = actv
        if rooms.d154.door_entity == ['Louie'] or rooms.d154.door_entity == ['Jeff']:
            rooms.d154.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d154.door_entity)
    if r154.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d154.color = unprmt
    if r155.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d155.door_entity == []:
            rooms.d155.color = prmt
        if rooms.d155.door_entity != []:
            rooms.d155.color = actv
        if rooms.d155.door_entity == ['Louie'] or rooms.d155.door_entity == ['Jeff']:
            rooms.d155.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d155.door_entity)
    if r155.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d155.color = unprmt
    if r156.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d156.door_entity == []:
            rooms.d156.color = prmt
        if rooms.d156.door_entity != []:
            rooms.d156.color = actv
        if rooms.d156.door_entity == ['Louie'] or rooms.d156.door_entity == ['Jeff']:
            rooms.d156.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d156.door_entity)
    if r156.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d156.color = unprmt
    if r157.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d157.door_entity == []:
            rooms.d157.color = prmt
        if rooms.d157.door_entity != []:
            rooms.d157.color = actv
        if rooms.d157.door_entity == ['Louie'] or rooms.d157.door_entity == ['Jeff']:
            rooms.d157.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d157.door_entity)
    if r157.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d157.color = unprmt
    if r158.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d158.door_entity == []:
            rooms.d158.color = prmt
        if rooms.d158.door_entity != []:
            rooms.d158.color = actv
        if rooms.d158.door_entity == ['Louie'] or rooms.d158.door_entity == ['Jeff']:
            rooms.d158.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d158.door_entity)
    if r158.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d158.color = unprmt
    if r159.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d159.door_entity == []:
            rooms.d159.color = prmt
        if rooms.d159.door_entity != []:
            rooms.d159.color = actv
        if rooms.d159.door_entity == ['Louie'] or rooms.d159.door_entity == ['Jeff']:
            rooms.d159.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d159.door_entity)
    if r159.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d159.color = unprmt
    if r160.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d160.door_entity == []:
            rooms.d160.color = prmt
        if rooms.d160.door_entity != []:
            rooms.d160.color = actv
        if rooms.d160.door_entity == ['Louie'] or rooms.d160.door_entity == ['Jeff']:
            rooms.d160.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d160.door_entity)
    if r160.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d160.color = unprmt
    if r161.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d161.door_entity == []:
            rooms.d161.color = prmt
        if rooms.d161.door_entity != []:
            rooms.d161.color = actv
        if rooms.d161.door_entity == ['Louie'] or rooms.d161.door_entity == ['Jeff']:
            rooms.d161.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d161.door_entity)
    if r161.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d161.color = unprmt
    if r162.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d162.door_entity == []:
            rooms.d162.color = prmt
        if rooms.d162.door_entity != []:
            rooms.d162.color = actv
        if rooms.d162.door_entity == ['Louie'] or rooms.d162.door_entity == ['Jeff']:
            rooms.d162.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d162.door_entity)
    if r162.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d162.color = unprmt
    if r163.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d163.door_entity == []:
            rooms.d163.color = prmt
        if rooms.d163.door_entity != []:
            rooms.d163.color = actv
        if rooms.d163.door_entity == ['Louie'] or rooms.d163.door_entity == ['Jeff']:
            rooms.d163.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d163.door_entity)
    if r163.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d163.color = unprmt
    if r164.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d164.door_entity == []:
            rooms.d164.color = prmt
        if rooms.d164.door_entity != []:
            rooms.d164.color = actv
        if rooms.d164.door_entity == ['Louie'] or rooms.d164.door_entity == ['Jeff']:
            rooms.d164.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d164.door_entity)
    if r164.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d164.color = unprmt
    if r165.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d165.door_entity == []:
            rooms.d165.color = prmt
        if rooms.d165.door_entity != []:
            rooms.d165.color = actv
        if rooms.d165.door_entity == ['Louie'] or rooms.d165.door_entity == ['Jeff']:
            rooms.d165.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d165.door_entity)
    if r165.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d165.color = unprmt
    if r166.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d166.door_entity == []:
            rooms.d166.color = prmt
        if rooms.d166.door_entity != []:
            rooms.d166.color = actv
        if rooms.d166.door_entity == ['Louie'] or rooms.d166.door_entity == ['Jeff']:
            rooms.d166.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d166.door_entity)
    if r166.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d166.color = unprmt
    if r167.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d167.door_entity == []:
            rooms.d167.color = prmt
        if rooms.d167.door_entity != []:
            rooms.d167.color = actv
        if rooms.d167.door_entity == ['Louie'] or rooms.d167.door_entity == ['Jeff']:
            rooms.d167.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d167.door_entity)
    if r167.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d167.color = unprmt
    if r168.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d168.door_entity == []:
            rooms.d168.color = prmt
        if rooms.d168.door_entity != []:
            rooms.d168.color = actv
        if rooms.d168.door_entity == ['Louie'] or rooms.d168.door_entity == ['Jeff']:
            rooms.d168.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d168.door_entity)
    if r168.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d168.color = unprmt
    if r169.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d169.door_entity == []:
            rooms.d169.color = prmt
        if rooms.d169.door_entity != []:
            rooms.d169.color = actv
        if rooms.d169.door_entity == ['Louie'] or rooms.d169.door_entity == ['Jeff']:
            rooms.d169.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d169.door_entity)
    if r169.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d169.color = unprmt
    if r170.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d170.door_entity == []:
            rooms.d170.color = prmt
        if rooms.d170.door_entity != []:
            rooms.d170.color = actv
        if rooms.d170.door_entity == ['Louie'] or rooms.d170.door_entity == ['Jeff']:
            rooms.d170.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d170.door_entity)
    if r170.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d170.color = unprmt
    if r171.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d171.door_entity == []:
            rooms.d171.color = prmt
        if rooms.d171.door_entity != []:
            rooms.d171.color = actv
        if rooms.d171.door_entity == ['Louie'] or rooms.d171.door_entity == ['Jeff']:
            rooms.d171.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d171.door_entity)
    if r171.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d171.color = unprmt
    if r172.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d172.door_entity == []:
            rooms.d172.color = prmt
        if rooms.d172.door_entity != []:
            rooms.d172.color = actv
        if rooms.d172.door_entity == ['Louie'] or rooms.d172.door_entity == ['Jeff']:
            rooms.d172.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d172.door_entity)
    if r172.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d172.color = unprmt
    if r173.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d173.door_entity == []:
            rooms.d173.color = prmt
        if rooms.d173.door_entity != []:
            rooms.d173.color = actv
        if rooms.d173.door_entity == ['Louie'] or rooms.d173.door_entity == ['Jeff']:
            rooms.d173.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d173.door_entity)
    if r173.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d173.color = unprmt
    if r174.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d174.door_entity == []:
            rooms.d174.color = prmt
        if rooms.d174.door_entity != []:
            rooms.d174.color = actv
        if rooms.d174.door_entity == ['Louie'] or rooms.d174.door_entity == ['Jeff']:
            rooms.d174.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d174.door_entity)
    if r174.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d174.color = unprmt
    if r175.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d175.door_entity == []:
            rooms.d175.color = prmt
        if rooms.d175.door_entity != []:
            rooms.d175.color = actv
        if rooms.d175.door_entity == ['Louie'] or rooms.d175.door_entity == ['Jeff']:
            rooms.d175.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d175.door_entity)
    if r175.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d175.color = unprmt
    if r176.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d176.door_entity == []:
            rooms.d176.color = prmt
        if rooms.d176.door_entity != []:
            rooms.d176.color = actv
        if rooms.d176.door_entity == ['Louie'] or rooms.d176.door_entity == ['Jeff']:
            rooms.d176.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d176.door_entity)
    if r176.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d176.color = unprmt
    if r177.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d177.door_entity == []:
            rooms.d177.color = prmt
        if rooms.d177.door_entity != []:
            rooms.d177.color = actv
        if rooms.d177.door_entity == ['Louie'] or rooms.d177.door_entity == ['Jeff']:
            rooms.d177.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d177.door_entity)
    if r177.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d177.color = unprmt
    if r178.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d178.door_entity == []:
            rooms.d178.color = prmt
        if rooms.d178.door_entity != []:
            rooms.d178.color = actv
        if rooms.d178.door_entity == ['Louie'] or rooms.d178.door_entity == ['Jeff']:
            rooms.d178.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d178.door_entity)
    if r178.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d178.color = unprmt
    if r179.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d179.door_entity == []:
            rooms.d179.color = prmt
        if rooms.d179.door_entity != []:
            rooms.d179.color = actv
        if rooms.d179.door_entity == ['Louie'] or rooms.d179.door_entity == ['Jeff']:
            rooms.d179.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d179.door_entity)
    if r179.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d179.color = unprmt
    if r180.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d180.door_entity == []:
            rooms.d180.color = prmt
        if rooms.d180.door_entity != []:
            rooms.d180.color = actv
        if rooms.d180.door_entity == ['Louie'] or rooms.d180.door_entity == ['Jeff']:
            rooms.d180.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d180.door_entity)
    if r180.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d180.color = unprmt
    if r181.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d181.door_entity == []:
            rooms.d181.color = prmt
        if rooms.d181.door_entity != []:
            rooms.d181.color = actv
        if rooms.d181.door_entity == ['Louie'] or rooms.d181.door_entity == ['Jeff']:
            rooms.d181.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d181.door_entity)
    if r181.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d181.color = unprmt
    if r182.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d182.door_entity == []:
            rooms.d182.color = prmt
        if rooms.d182.door_entity != []:
            rooms.d182.color = actv
        if rooms.d182.door_entity == ['Louie'] or rooms.d182.door_entity == ['Jeff']:
            rooms.d182.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d182.door_entity)
    if r182.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d182.color = unprmt
    if r183.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d183.door_entity == []:
            rooms.d183.color = prmt
        if rooms.d183.door_entity != []:
            rooms.d183.color = actv
        if rooms.d183.door_entity == ['Louie'] or rooms.d183.door_entity == ['Jeff']:
            rooms.d183.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d183.door_entity)
    if r183.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d183.color = unprmt
    if r184.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d184.door_entity == []:
            rooms.d184.color = prmt
        if rooms.d184.door_entity != []:
            rooms.d184.color = actv
        if rooms.d184.door_entity == ['Louie'] or rooms.d184.door_entity == ['Jeff']:
            rooms.d184.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d184.door_entity)
    if r184.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d184.color = unprmt
    if r185.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d185.door_entity == []:
            rooms.d185.color = prmt
        if rooms.d185.door_entity != []:
            rooms.d185.color = actv
        if rooms.d185.door_entity == ['Louie'] or rooms.d185.door_entity == ['Jeff']:
            rooms.d185.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d185.door_entity)
    if r185.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d185.color = unprmt
    if r186.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d186.door_entity == []:
            rooms.d186.color = prmt
        if rooms.d186.door_entity != []:
            rooms.d186.color = actv
        if rooms.d186.door_entity == ['Louie'] or rooms.d186.door_entity == ['Jeff']:
            rooms.d186.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d186.door_entity)
    if r186.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d186.color = unprmt
    if r187.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d187.door_entity == []:
            rooms.d187.color = prmt
        if rooms.d187.door_entity != []:
            rooms.d187.color = actv
        if rooms.d187.door_entity == ['Louie'] or rooms.d187.door_entity == ['Jeff']:
            rooms.d187.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d187.door_entity)
    if r187.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d187.color = unprmt
    if r188.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d188.door_entity == []:
            rooms.d188.color = prmt
        if rooms.d188.door_entity != []:
            rooms.d188.color = actv
        if rooms.d188.door_entity == ['Louie'] or rooms.d188.door_entity == ['Jeff']:
            rooms.d188.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d188.door_entity)
    if r188.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d188.color = unprmt
    if r189.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d189.door_entity == []:
            rooms.d189.color = prmt
        if rooms.d189.door_entity != []:
            rooms.d189.color = actv
        if rooms.d189.door_entity == ['Louie'] or rooms.d189.door_entity == ['Jeff']:
            rooms.d189.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d189.door_entity)
    if r189.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d189.color = unprmt
    if r190.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d190.door_entity == []:
            rooms.d190.color = prmt
        if rooms.d190.door_entity != []:
            rooms.d190.color = actv
        if rooms.d190.door_entity == ['Louie'] or rooms.d190.door_entity == ['Jeff']:
            rooms.d190.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d190.door_entity)
    if r190.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d190.color = unprmt
    if r191.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d191.door_entity == []:
            rooms.d191.color = prmt
        if rooms.d191.door_entity != []:
            rooms.d191.color = actv
        if rooms.d191.door_entity == ['Louie'] or rooms.d191.door_entity == ['Jeff']:
            rooms.d191.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d191.door_entity)
    if r191.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d191.color = unprmt
    if r192.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d192.door_entity == []:
            rooms.d192.color = prmt
        if rooms.d192.door_entity != []:
            rooms.d192.color = actv
        if rooms.d192.door_entity == ['Louie'] or rooms.d192.door_entity == ['Jeff']:
            rooms.d192.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d192.door_entity)
    if r192.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d192.color = unprmt
    if r193.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d193.door_entity == []:
            rooms.d193.color = prmt
        if rooms.d193.door_entity != []:
            rooms.d193.color = actv
        if rooms.d193.door_entity == ['Louie'] or rooms.d193.door_entity == ['Jeff']:
            rooms.d193.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d193.door_entity)
    if r193.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d193.color = unprmt
    if r194.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d194.door_entity == []:
            rooms.d194.color = prmt
        if rooms.d194.door_entity != []:
            rooms.d194.color = actv
        if rooms.d194.door_entity == ['Louie'] or rooms.d194.door_entity == ['Jeff']:
            rooms.d194.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d194.door_entity)
    if r194.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d194.color = unprmt
    if r195.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d195.door_entity == []:
            rooms.d195.color = prmt
        if rooms.d195.door_entity != []:
            rooms.d195.color = actv
        if rooms.d195.door_entity == ['Louie'] or rooms.d195.door_entity == ['Jeff']:
            rooms.d195.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d195.door_entity)
    if r195.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d195.color = unprmt
    if r196.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d196.door_entity == []:
            rooms.d196.color = prmt
        if rooms.d196.door_entity != []:
            rooms.d196.color = actv
        if rooms.d196.door_entity == ['Louie'] or rooms.d196.door_entity == ['Jeff']:
            rooms.d196.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d196.door_entity)
    if r196.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d196.color = unprmt
    if r197.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d197.door_entity == []:
            rooms.d197.color = prmt
        if rooms.d197.door_entity != []:
            rooms.d197.color = actv
        if rooms.d197.door_entity == ['Louie'] or rooms.d197.door_entity == ['Jeff']:
            rooms.d197.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d197.door_entity)
    if r197.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d197.color = unprmt
    if r198.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d198.door_entity == []:
            rooms.d198.color = prmt
        if rooms.d198.door_entity != []:
            rooms.d198.color = actv
        if rooms.d198.door_entity == ['Louie'] or rooms.d198.door_entity == ['Jeff']:
            rooms.d198.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d198.door_entity)
    if r198.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d198.color = unprmt
    if r199.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d199.door_entity == []:
            rooms.d199.color = prmt
        if rooms.d199.door_entity != []:
            rooms.d199.color = actv
        if rooms.d199.door_entity == ['Louie'] or rooms.d199.door_entity == ['Jeff']:
            rooms.d199.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d199.door_entity)
    if r199.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d199.color = unprmt
    if r200.collidepoint(mouse_pos[0],mouse_pos[1]) == True:
        if rooms.d200.door_entity == []:
            rooms.d200.color = prmt
        if rooms.d200.door_entity != []:
            rooms.d200.color = actv
        if rooms.d200.door_entity == ['Louie'] or rooms.d200.door_entity == ['Jeff']:
            rooms.d200.color = safe
        if event.type == py.MOUSEBUTTONDOWN:
            print(rooms.d200.door_entity)
    if r200.collidepoint(mouse_pos[0],mouse_pos[1]) != True:
        rooms.d200.color = unprmt

    py.display.flip()
    py.time.delay(10)
