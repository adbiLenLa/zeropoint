#
#   11cau_4y0:0zazL:vvs:::
#   kakacau_kiuaiTa
#
#   jones.john.david@gmail.com
#--------------------------
exec(open("koLa_kixpu.py").read())
#--------------------------
from flask import Flask

#--------------------------
"""
class bavhaL:
    def __init__(o, moL="ozazL"):
        o.moL = moL
        o.oaTa = oa(si=moL)
        o.ia = o.oaTa.uiaa(moL)

class hoLenia:
    def __init__(o, LimoL=[]):
        o.LimoL = LimoL
        i0 = 0
        o.iLen = len(LimoL)
        o.LibavhaL = []
        while i0 < o.iLen:
            bavhaL_ = bavhaL(o.LimoL[i0])
            o.LibavhaL.append(bavhaL_)
            i0 += 1

"""
#--------------------------
def ua_kiuaipa():
    global osTaa
    print(f"{osTaa.sai}")
    #----------------
    #osTaa.ua_kiuaipa()
    print("vxf")
    print("_x tuijudu")
    caiTi = input("caiTi :--) ")
    while caiTi != "_x":
        if caiTi == 'x':
            omoL = input("omoL: ")
            if omoL == "":
                omoL = "oxuozmon_kiuaiTi.txt"
            osTaa.uxuozmona(omoL)
        if caiTi == "v":
            omoL = input("omoL: ")
            if omoL == "":
                omoL = "ua_kiuaiTi.txt"
            osTaa.uvima(omoL)
        if caiTi == 'f':
            osTaa.ufofimnea()
        #------------
        print("vxf")
        print("_x tuijudu")
        caiTi = input("caiTi:--) ")
    #-----------------
    """
    i0 = 1
    while i0 < len(sys.argv):
        print(f"{sys.argv[i0]}")
        i0 += 1
    hoLenia_ka = hoLenia(sys.argv[1:])
    for bavhaL_ in hoLenia_ka.LibavhaL:
        print(bavhaL_)
    """
#--------------------------
app = Flask(__name__)
@app.route('/')
def home():
    return "saTan uamu kut"
def ua_kiuaika_Ta():
    print("uL da suni moL\n")
    #app.run()

#--------------------------
def ua_kiuaika():
    print("uL da suni moL\n")
    LimoL = ["saTan", "ozazL", "ashera"]
    hoLenia_Ta = hoLenia(LimoL)
    #---
    for bavhaL_ in hoLenia_Ta.LibavhaL:
        print(bavhaL_)
        #print(f"{bavhaL_.moL}:{bavhaL_.ia}\n")
    #---
    #hoLenia.so25 = "aeiou"
    #print(hoLenia_Ta.so25)
#--------------------------
def ua_kiuaiTa_Ta():
    print("uL da suni moL\n")
    #-----------
    moL = "jesus"
    bavhaL_Ta = bavhaL(moL)
    print(f"{bavhaL_Ta.moL}:{bavhaL_Ta.ia}\n")
#--------------------------
def ua_kiuaiTa():
    print("uL da suni moL\n")
    #-----------
    moL = "ozazL"
    oaTa = oa(si=moL)
    
    bavhaL = {"moL": moL, "eLi":oaTa.uiaa(moL)}
    print(bavhaL)


#--------------------------
if __name__ == '__main__':
    #app.run()
    osTaa = osTa()
    ua_kiuaipa()