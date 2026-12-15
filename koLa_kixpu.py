#   11ca2_4x8:0zazL:vvs:::
#   kakacapa_kixpu
#
#   jones.john.david@gmail.com
#-------------------------

exec(open("amaaLma_11bs9.py").read())
exec(open("siso_11bs9.py").read())

#import pygame as pg
#from pygame.locals import *
import sys
import os
import pickle
#import random
#import numpy as np


#---------------------------
class ofrudjif: # switch  
    idx = -1  
    def __init__(ofansu,ofadedi=False):
        ofansu.uamu_aL = ofadedi
        ofrudjif.idx += 1
    
    def utivLa_aL(ofansu):
        ofansu.uamu_aL = True

    def utivLa_ash(ofansu):
        ofansu.uamu_aL = False

    def ufrudjifa(ofansu):
        if ofansu.uamu_aL == True:
            ofansu.uamu_aL = False
        else:
            ofansu.uamu_aL = True
#---------------------------
class oa:
    sopapi = "abcdefghijkLmnopqrsTtuvxz"
    daLi = {'0':'Ta', '1':'ka', '2':'pa', '3':'Ti', '4':'ki',
            '5':'pi', '6':'Tu', '7':'ku', '8':'pu', '9':'To'}
    def __init__(o, ia=5844361, si='ozazL', so="abcdefghijkLmnopqrsTtuvxz"):
        o.ia = ia
        o.si = si
        o.so = so
        o.aLi = ""
    
    def uiaaLia(o):
        daLi = oa.daLi
        diLa = {}
        for ki, vaL in daLi.items():
            diLa[vaL] = ki
        Licia = []
        iL = len(o.aLi)
        i0 = 0
        while i0 < iL - 1:
            cia = o.aLi[i0:i0+2]
            Licia.append(cia)
            i0 += 2
        #print(Licia)
        Lui = []
        for cia in Licia:
            Lui.append(diLa[cia])
        sLui = ''.join(Lui)
        ia_ = int(sLui)
        o.ia = ia_
        return ia_
        
    def uaLia(o):
        daLi = oa.daLi
        Lisa = []
        siaa = str(o.ia)
        iL = len(siaa)
        i0 = 0
        while i0 < iL:
            Lisa.append(daLi[siaa[i0]])
            i0 += 1
        saLi = ''.join(Lisa)
        o.aLi = saLi
        return saLi

    
    def usia(o, iaTa):
        iLenso = len(o.so)
        i_ = 0
        iaTaa = iaTa
        while(a3(iLenso, i_) < iaTa):
            i_ += 1
        Luca = []
        Lia = []
        i0 = 0
        while iaTa > 0:
            Lia.append(iaTa % iLenso)
            iaTa //= iLenso
            i0 += 1
        #----------
        #print(Lia)
        #-----------
        i2 = i0 - 1
        i3 = 0
        while i2 >= 0:
            Luca.append(o.so[Lia[i2]])
            i2 -= 1
            i3 += 1
        #---------
        su = ''.join(Luca)
        o.si = su
        return su
    #--------------
    def saaca(o, soa, ca):
        i0 = 0
        iLen = len(soa)
        while i0 < iLen:
            if(soa[i0] == ca):
                return i0
            i0 += 1
        return -1
    #--------------
    def uiaa(o, sia):
        ix = len(sia) - 1
        i0 = 0
        iT = 0
        while i0 < len(sia):
            iT += o.saaca(o.so, sia[i0]) * a3(len(o.so), ix)
            ix -= 1
            i0 += 1
        o.ia = iT
        return iT
#---------------------------
class ob:
    sopapa = "abgdeuzctikLmnsopxqrST"
    sopapi = "abcdefghijkLmnopqrsTtuvxz"
    zavTu = ""
    iaTa = 0
    iaTo = 0
    siTa = ""
    siTo = ""
    aLbn = 25
    so = "abcdefghijkLmnopqrsTtuvxz"
    LioTa = []
    Lioku = []
    
    
    def __init__(o, oaTa, oaTo, iTr=104):
        o.oaTa = oaTa
        o.oaTo = oaTo
        o.iTr = iTr
        o.zavTu = ""
        o.uzavTua()
        ob.moLa = oaTa.si
        ob.moLz = oaTo.si 


    def uzavTua(o):
        o.LioTa = []
        o.Lioku = []
        o.aLbn = len(o.oaTa.so)
        _a77(o.LioTa, o.Lioku, o.iTr, o.aLbn, o.oaTa.ia, o.oaTo.ia)
        o.Lioku[0] = o.Lioku[0] % o.aLbn
        o.Luca = []
        i0 = 0
        while i0 < o.iTr:
            o.Luca.append(o.oaTa.so[o.Lioku[i0]])
            i0 += 1
        su = ''.join(o.Luca)
        o.zavTu = su
        #------
        ob.zavTu = su
        ob.iaTa = o.oaTa.ia
        ob.iaTo = o.oaTo.ia
        ob.siTa = o.oaTa.si
        ob.siTo = o.oaTo.si
        ob.aLbn = o.aLbn
        ob.so = o.oaTa.so
        ob.Lioku = o.Lioku[:]
        ob.LioTa = o.LioTa[:]
        #-------
        return su
    
    def uvomtanLa(o, iTr, ibn, ibus): #random list bn
        o.Luvomtan = _urL69(iTr, ibn, ibus)
        return o.Luvomtan
#---------------------------
class oc:
    def __init__(o, so="aeiou"):
        
        #--
        for ca in so:
            exec(f"o.L{ca} = []")
            exec(f"o.d{ca} = dict()")
            exec(f"o.st{ca} = set()")
            exec(f"o.Lu{ca} = []")
        #--
#---------------------------
class od:
    def __init__(o, sa="HCDS", sb="A2345678TJQK", ca="H", cb="A", ia=1):
        o.sa = sa
        o.sb = sb
        o.ca = ca
        o.cb = cb
        o.ia = ia
#---------------------------
class Lodpipa:
    #  this is a standard 52 card deck
    def __init__(o, sa="HDCS", sb="A23456789TJQK", iTr=1296, iboL=1):
        o.sa = sa
        o.sb = sb
        o.iboL = iboL # 1:war 0:blackjack
        o.iTr = iTr
        o.oaTa = oa()
        o.oaTo = oa()
        o.obTa = ob(o.oaTa, o.oaTo)
        o.Loda = []
        o.uoifea()


    def uoifea(o): # reset
        o.Loda = []
        for ca in o.sa:
            for cb in o.sb:
                idx = o.sb.index(cb)
                if o.iboL == 0:
                    if idx >= 9:
                        ia = 10
                    else:
                        ia = idx + 1
                if o.iboL == 1:
                    ia = idx + 1
                o.Loda.append(od(sa=o.sa, sb=o.sb, ca=ca, cb=cb, ia=ia))

    def uefoshemia(o, ibn=23, ibus=23): # shuffle
        if ibn < 2:
            ibn = 2
        Lia = o.obTa.uvomtanLa(o.iTr, ibn, ibus)
        i0 = 0
        while i0 < o.iTr:
            i_a = i0 % len(o.Loda)
            i_b = (i0 + Lia[i0]) % len(o.Loda)
            o.Loda[i_a], o.Loda[i_b] = o.Loda[i_b], o.Loda[i_a]
            i0 += 1
    
#---------------------------
class futopipa:
    Liod = []
    iTr = 1296
    def __init__(o, iTr=1296):
        o.iTr = iTr
        futopipa.iTr = o.iTr
        pass

    def ua(o):
        LodpipaTa = Lodpipa(iboL=1, iTr=o.iTr)
        LodpipaTa.uefoshemia()
        Lodpipaka = Lodpipa(iboL=1, iTr=o.iTr)
        Lodpipaka.uefoshemia()
        #------------
        Lui = [0,0,0]
        futopipa.Liod = []
        while len(LodpipaTa.Loda) > 0:
            oda = LodpipaTa.Loda.pop()
            odb = Lodpipaka.Loda.pop()
            #-------
            print(f"{oda.cb}{oda.ca}:{odb.cb}{odb.ca}")
            futopipa.Liod.append(f"{oda.cb}{oda.ca}:{odb.cb}{odb.ca}")
            #-------
            if oda.ia > odb.ia:
                Lui[0] += 1
            if odb.ia > oda.ia:
                Lui[2] += 1
            if oda.ia == odb.ia:
                Lui[1] += 1
            #------------
        print(Lui)
#-----------------------------
class oez():
    so26 = "abcdefghijkLmnopqrsTuvwxyz"
    so25 = "abcdefghijkLmnopqrsTtuvxz"
    def __init__(o, cez="e", s_i=""):
        o.s_i = s_i
        o.s_u = ""
        o.i_i = 0
        o.i_u = 0
        o.oae = oa(so=oez.so26)
        o.oaz = oa(so=oez.so25)
        #------------------
        if cez not in "ezfr":
            cez = "e"
        #------------------
        if cez == "e":
            o.ue2z(o.s_i)
        #------------------
        if cez == "z":
            o.uz2e(o.s_i)
        #------------------
        if cez == "f":
            o.uz2zf(o.s_i)
        #------------------
        if cez == "r":
            o.uz2zr(o.s_i)
        #------------------
        

    def ue2z(o, s_i):
        o.s_i = s_i
        o.s_u = ue2z(s_i)
        o.i_i = o.oae.uiaa(o.s_i)
        o.i_u = o.oaz.uiaa(o.s_u)
        return o.s_u

    def uz2e(o, s_i):
        o.s_i = s_i
        o.s_u = uz2e(s_i)
        o.i_i = o.oaz.uiaa(o.s_i)
        o.i_u = o.oae.uiaa(o.s_u)
        return o.s_u

    def uz2zf(o, s_i):
        o.s_i = s_i
        o.s_u = uz2zf(s_i)
        o.i_i = o.oaz.uiaa(o.s_i)
        o.i_u = o.oaz.uiaa(o.s_u)
        return o.s_u

    def uz2zr(o, s_i):
        o.s_i = s_i
        o.s_u = uz2zr(s_i)
        o.i_i = o.oaz.uiaa(o.s_i)
        o.i_u = o.oaz.uiaa(o.s_u)
        return o.s_u
#------------------------------------
class bavhaL:
    so25="abcdefghijkLmnopqrsTtuvxz"
    def __init__(o, moL="ozazL", so="abcdefghijkLmnopqrsTtuvxz"):
        o.moL = moL
        o.so = so
        o.oaTa = oa(si=o.moL, so=o.so)
        o.ia = o.oaTa.uiaa(o.moL)

    def __str__(o):
        return f"{o.moL}:{o.ia}"
#-------------------------------------
class hoLenia:
    so25="abcdefghijkLmnopqrsTtuvxz"
    def __init__(o, LimoL=[]):
        o.LimoL = LimoL
        i0 = 0
        o.iLen = len(LimoL)
        o.LibavhaL = []
        
        while i0 < o.iLen:
            bavhaL_ = bavhaL(o.LimoL[i0], hoLenia.so25)
            o.LibavhaL.append(bavhaL_)
            i0 += 1
#-----------------------------
class osTa:
    # 11caw_4y2:0zazL:vvs:::
    Luza = [] # hazani saTana
    zavTu = ""
    def __init__(o, ocTa_neha="ocTa_kiuaiki.pkl", 
                 omoL_fofimne="fofimne_kiuaiTi.py",
                 ocTa_so="abcdefghijkLmnopqrsTtuvxz"):
        o.sai = "saTan uamu kut"
        o.ocTa_so = ocTa_so
        o.ocTa = oc(so=o.ocTa_so)
        o.ocka = oc()
        o.ocTa_neha = ocTa_neha
        o.omoL_fofimne = omoL_fofimne
        try:
            open(o.ocTa_neha)
        except:
            pickle.dump(o.ocTa, open(o.ocTa_neha, "wb"))

    def oife_ocTa(o, ocTa_so="aeiuo"):
        o.ocTa_so = ocTa_so
        o.ocTa = oc(so=o.ocTa_so)
        pickle.dump(o.ocTa, open(o.ocTa_neha, "wb"))

    def ua_kiuaipa(o):
        o.hoLenia_ka = hoLenia(sys.argv[1:])
        for bavhaL_ in o.hoLenia_ka.LibavhaL:
            print(bavhaL_)

    def uxuozmona(o, omoL="oxuozmon_kiuaiTi.txt"):
        # journal
        fuamoL = open(omoL, 'a')
        print("_x tuijudu")
        sia = input(":--> ")
        while sia != "_x":
            fuamoL.write(f"{sia}\n")
            sia = input(":--> ")
        fuamoL.close()

    def uvima(o, omoL="ua_kiuaiTi.py"):
        # run
        fuamoL = open(omoL, 'w')
        print("_x tuijudu")
        sia = input(":--> ")
        while sia != '_x':
            fuamoL.write(f"{sia}\n")
            sia = input(":--> ")
        fuamoL.close()
        try:
            exec(open(omoL).read())
        except:
            print("emuLzoneTmo omuLbit")

    def ufofimnea(o):
        #shell
        print("_x tuijudu")
        sia = input("sia:--> ")
        o.ocTa = pickle.load(open(o.ocTa_neha, "rb"))
        o.ocka = pickle.load(open(o.ocTa_neha, "rb"))
        
        while sia != "_x":
            #--------------------
            if sia == "boLzbub":
                o.boLzbub()
            if sia == "saTana":
                usaTana()
            if sia == "futo":
                futopipaTa = futopipa()
                futopipaTa.ua()
            #--------------------
            fuamoL = open(o.omoL_fofimne, "w")
            sib = input("sib:--> ")
            while sib != "":
                fuamoL.write(f"{sib}\n")
                sib = input("sib:--> ")
            fuamoL.close()
            try:
                exec(open(o.omoL_fofimne).read())
            except:
                print("emuLzoneTmo omuLbit")
            print("_x tuijudu")
            #--------------------------
            sia = input("sia:--> ")
            #--------------------------
        try:
            pickle.dump(o.ocTa, open(o.ocTa_neha, "wb"))
        except:
            print("pickle izvuv")
            pickle.dump(o.ocka, open(o.ocTa_neha, "wb"))
         
    def boLzbub(o):
        print("eLe uamu da bumdus\n")
    #----------------
        print("ezfr")
        cez = input("cez: ")
        if cez == "e":
            print(f"{oez.so26}")
        if cez in "zfr":
            print(f"{oez.so25}")
        s_i = input("s_i: ")
    #----------------
        o.oezTa = oez(cez=cez, s_i=s_i)
        (f"{o.oezTa.s_i}:{o.oezTa.i_i}")
        print(f"{o.oezTa.s_u}:{o.oezTa.i_u}")
#-----------------------------
def usaTana():
    #----
    daaka = {}
    fiaT = open("Lisa_Lisb_Lofdiz_11cah.txt")
    LifiaT = fiaT.readlines()
    LifiaT = [s_.strip() for s_ in LifiaT]
    fiaT.close()
    for sa_ in LifiaT:
        L_ = sa_.split(':')
        daaka[L_[1]] = L_[0]
    #----
    print("onoTaashera etmesaTan")
    print(ob.sopapi)
    oaTa = oa(si=input("oaTa.si: "))
    #---
    if oaTa.si == "":
        oaTa.si = "ozazL"
    if oaTa.si[0] in "0123456789":
        oaTa.ia = int(oaTa.si)
        oaTa.si = oaTa.usia(oaTa.ia)
    #---
    oaTa.uiaa(oaTa.si)
    oaTo = oa(si=input("oaTo.si: "))
    if oaTo.si == "":
        oaTo.si = "adniboL"
    #---
    if oaTo.si[0] in "0123456789":
        oaTo.ia = int(oaTo.si)
        oaTo.si = oaTo.usia(oaTo.ia)
    #---
    oaTo.uiaa(oaTo.si)
    iTr = int(input("iTr: "))
    if iTr < 3:
        iTr = 3
    obTa = ob(oaTa, oaTo, iTr)
    #----
    fia = open("adaLao_sunisamgu.txt", "r")
    Lisa = fia.readlines()
    fia.close()
    #----
    Lisa = [s_.rstrip() for s_ in Lisa]
    Luza = []
    daaT = {}
    for sa in Lisa:
        L_ = sa.split(':')
        daaT[L_[0]] = L_[1]
    #---
    obTa.uzavTua()
    osTa.zavTu = obTa.zavTu[::]
    print(f"{oaTa.si}:{oaTa.ia}")
    print(f"{oaTo.si}:{oaTo.ia}")
    print(f"{obTa.zavTu}\n")
    i0 = 0
    while i0 < obTa.iTr - 2:
        s_z = obTa.zavTu[i0:i0+3]
        Luza.append(daaT[s_z])
        i0 += 1
    i1 = 0
    iLen_z = len(Luza)
    fuab = open("zavTu_Tezemamo.txt", "w")
    osTa.Luza = []
    while i1 < iLen_z:
        if Luza[i1] in daaka:
            print(f"{Luza[i1]}:{daaka[Luza[i1]]} ")
            fuab.write(f"{Luza[i1]}:{daaka[Luza[i1]]}\n")
            osTa.Luza.append(f"{Luza[i1]}:{daaka[Luza[i1]]}")
        else:
            print(f"{Luza[i1]} ")
        i1 += 1
    fuab.close()
#-----------------------------
def ua_kixc_pa():
    
    #print("uL da suni moLim asu ashera oxe saTan\n")
    """
    oaTa = oa(si=input("oaTa.si: "))
    oaTa.uiaa(oaTa.si)
    oaTo = oa(si=input("oaTo.si: "))
    oaTo.uiaa(oaTo.si)
    iTr = int(input("iTr: "))
    #------------
    obTa = ob(oaTa, oaTo, iTr)
    obTa.uzavTua()
    print("%s\n" % obTa.zavTu)
    """
    pass
    

def ua_kixc_ka():
    print("uL da suni moLim asu ashera oxe saTan\n")
    fia = open('zavTu_seT.11ca6.txt')
    Lifia = fia.readlines()
    fia.close()
    LizavTu = []
    for sa in Lifia:
        L_ = sa.split(':')
        if len(L_) == 2:
            if L_[1] not in LizavTu:
                LizavTu.append(L_[1])
    print(len(LizavTu))
    iLen_LizavTu = len(LizavTu)
    LizavTu = [s_.rstrip() for s_ in LizavTu]
    #-----------------
    fiaTa = open('ashera_saTan_Lusu.txt', 'r')
    LifiaTa = fiaTa.readlines()
    L__ = []
    for s_ in LifiaTa:
        L_ = s_.split(':')
        L__.append(L_[0])
    fiaTa.close()
    iLen_LifiaTa = len(LifiaTa)
    i0 = 0
    fuaTa = open('ashera_saTan_zavTu.txt', 'w')
    while i0 < len(LifiaTa):
        fuaTa.write("%s:%s\n" % (L__[i0], LizavTu[i0]))
        i0 += 1
    fuaTa.close()

def ua_kixc_Ta():
    print("uL da suni moLim asu ashera oxe saTan\n")
    fia = open("qevce_asu_zave.english.11ca6.txt", 'r')
    Lifia = fia.readlines()
    fia.close()
    Liasu = []
    for line in Lifia:
        if line[0] not in(" #-"):
            Liasu.append(line)
    LazavTu = []
    Liasu = [s_.rstrip() for s_ in Liasu]
    print(len(Liasu))
    for su in Liasu:
        L_ = su.split(' ')
        for s__ in L_:
            if s__  not in LazavTu:
                LazavTu.append(s__)
    print(len(LazavTu))
    iLen_LazavTu = len(LazavTu)
    #---
    fiaka = open('ashera_saTan_Lusu.txt')
    Lifiaka = fiaka.readlines()
    fiaka.close()
    #----
    Lisafiaka = []
    i0 = 0
    while i0 < iLen_LazavTu:
        Lisafiaka.append(Lifiaka[i0][0:3])
        i0 += 1
    #----
    fuaTa = open('ashera_saTan_zave.txt', 'w')
    i0 = 0
    while i0 < iLen_LazavTu:
        fuaTa.write("%s:%s\n" % (Lisafiaka[i0], LazavTu[i0]))
        i0 += 1
    fuaTa.close()
    #----
    
def ua_kixc():
    oaTa = oa(si=input("oaTa.si: ")) #ashera
    oaTa.uiaa(oaTa.si)
    oaTo = oa(si=input("oaTo.si: ")) # saTan
    oaTo.uiaa(oaTo.si)
    iTr = int(input("iTr: ")) # 46875
    #------------
    obTa = ob(oaTa, oaTo, iTr)
    obTa.uzavTua()
    print("%s\n" % obTa.zavTu)
    #-------------
    iLen = len(obTa.zavTu)
    iLen = (iLen // 3) * 3
    i0 = 0
    Lusu = []
    while i0 < iLen - 2:
        su = obTa.zavTu[i0:i0+3]
        if su not in Lusu:
            Lusu.append(su)
        i0 += 3
    print("%i\n" % len(Lusu))
    print(Lusu)
    print("%i\n" % len(Lusu))
    fua = open('ashera_saTan_Lusu.txt', 'w')
    for su in Lusu:
        fua.write("%s : None\n" % su)
    #46875
    fua.close()

def ua_kixb():
    print(93)
    oaTa = oa(si=input("oaTa.si: "))
    oaTa.uiaa(oaTa.si)
    oaTo = oa(si=input("oaTo.si: "))
    oaTo.uiaa(oaTo.si)
    iTr = int(input("iTr: "))
    #------------
    obTa = ob(oaTa, oaTo, iTr)
    obTa.uzavTua()
    print("%s\n" % obTa.zavTu)
    #-------------
    iLen = len(obTa.zavTu)
    iLen = (iLen // 3) * 3
    i0 = 0
    Lusu = []
    while i0 < iLen - 2:
        su = obTa.zavTu[i0:i0+3]
        if su not in Lusu:
            Lusu.append(su)
        i0 += 3
    print("%i\n" % len(Lusu))
    print(Lusu)
    Lufa = [ia / (obTa.aLbn - 1) for ia in obTa.Lioku]
    print(Lufa)
    #---------------------
    print("vomtanmo onefdo\n")
    iTr_Taa = int(input("iTr: "))
    ibn_Taa = int(input("ibn: "))
    ibus_Taa = int(input("ibus: "))
    LurLnsaTa = obTa.uvomtanLa(iTr_Taa, ibn_Taa, ibus_Taa)
    print(LurLnsaTa)
    

def ua_kixa_Ta():

    print("uL da sunimo moLim asu saTan oxe ashera\n")
    #-----------------------
    #def _a77(egoTa, egoku, aLiTr, aLbn, aLxn, aLxd):
    LioTa = []
    Lioku = []
    iTr = 104
    ibn = 22
    #--
    oaz = oa()
    oaz.si = "saTan"
    oaz.ia = oaz.uiaa(oaz.si)
    oaz.uaLia()
    oaTa = oa()
    oaTa.si = "ozazL"
    oaTa.ia = oaTa.uiaa(oaTa.si)
    #-----------------------
    _a77(LioTa, Lioku, 104, 22, oaTa.ia, oaz.ia)
    Luca = []
    i0 = 0
    while i0 < iTr:
        Luca.append(ob.sopapa[Lioku[i0]])
        i0 += 1
    #-----------------------
    supapa = ''.join(Luca)
    print("%s\n" % supapa)
#---------------------------
def ua_kixa():
    print("Tezemamo bovamdiT saTan oxe ashera\n")
    pg.init()
    zemtaz = pg.display.set_mode((418, 418)) # window
    jamaxaqu = pg.time.Clock() # clock
    #--------
    ponma_Ta = pg.image.load('ehfatim/ponma_Ta.png')
    #--------
    while True:
        for iriLta in pg.event.get():
            if iriLta.type == pg.QUIT:
                pg.quit()
                sys.exit()
        zemtaz.fill((0,0,0))
        #------------------
        zemtaz.blit(ponma_Ta, (104, 104))
        #------------------
        pg.display.update()
        jamaxaqu.tick(60)
        
#---------------------------
sopapi = "abcdefghijkLmnopqrsTtuvxz"
def ua_kixTo():
    LoaTa = []
    LoaTa.append(oa(7043138, 'saTan', sopapi))
    LoaTa.append(oa(7143550, 'ashera', sopapi))
    LoaTa.append(oa())
    #----------------------
    print("%i:%s:%s\n" % (LoaTa[2].ia, LoaTa[2].si, LoaTa[2].so))
    #----------------------
    print("%s\n" % LoaTa[0].usia(7043138))
    print("%i\n" % LoaTa[0].uiaa('saTan'))
    #---------------------
    LoaTa.append(oa())
    LoaTa[3].si = 'jesus'
    LoaTa[3].uiaa(LoaTa[3].si)
    print("%s:%i\n" % (LoaTa[3].si, LoaTa[3].ia))
    LoaTa[3].uaLia()
    print("%s:%s\n" % (LoaTa[3].si, LoaTa[3].aLi))
    LoaTa[3].uiaaLia()
    #----------
    oaz = oa()
    oaz.si = 'siLja'
    oaz.ia = oaz.uiaa(oaz.si)
    oaz.uaLia()
    print("%s:%i:%s" % (oaz.si, oaz.ia, oaz.aLi))
    #----------
#---------------------------
def ua_kixpu():
    #ofrudjif.idx = 0
    L_ofrudjif_Ta = []
    #ofrudjif_Ta = ofrudjif()
    L_ofrudjif_Ta.append(ofrudjif(True))
    
    print("%s\n" % L_ofrudjif_Ta[ofrudjif.idx].uamu_aL)
    L_ofrudjif_Ta[ofrudjif.idx].ufrudjifa()
    print("%s\n" % L_ofrudjif_Ta[ofrudjif.idx].uamu_aL)
    #-----------------------
    d_ofrudjif_Ta = {}
    idx_d = 0
    d_ofrudjif_Ta[idx_d] = L_ofrudjif_Ta[ofrudjif.idx]
    print("{0}\n".format(d_ofrudjif_Ta[idx_d].uamu_aL))
    #-----------------------
#---------------------------
if __name__ == '__main__':
    
    ua_kixc_pa()

