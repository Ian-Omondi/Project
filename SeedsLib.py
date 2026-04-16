import time
dir = {
    "F" : "Forward",
    "L" : "Left",
    "R" : "Right"
}
class seeds:
    class s2575838:
        class attack:
            def Seek(door:int = 0):
                rooms=[142,175,200]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Figure(door=None):
                rooms=[113,121]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Giggle(door=None,rooms=[]):
                rooms=[128,155,173]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Gloombats(door=None):
                rooms=[115,131,133,153,171]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Rush(door=None):
                rooms=[109,123,133,153,160,165]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Ambush(door=None):
                rooms=[172]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Eyes(door=None):
                rooms=[118,134,171]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Dupe(door=None):
                rooms=[114,117,122,124,126,131,135,136,139,140,152,154,155,158,160,170,171]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Halt(door=None):
                rooms=[119]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Louie(door=None):
                rooms=[110,139]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Jeff(door=None):
                rooms=[157]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
        class loot:
            def Battery_Pack(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Lighter(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Straplight(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Lockpick(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Laser_Pointer(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Shears(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Glowstick(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Bandage_Pack(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Alarm_Clock(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Bulklight(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Flashlight(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Multitool(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Vitamins(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
            def Crucifix(door=None):
                rooms=[]
                if 101 <= door <= 200:
                    if door in rooms:
                        return True
                    if door not in rooms:
                        return False
        class nav_info:
            class seek_path:
                def chase1(turn: int = 0):
                     path1=["L","R","R","R","L","R","L","R","F","L","R"]
                     if 1 <= turn <= len(path1):
                         return path1[turn-1]
                     if turn == 0:
                         return path1
                     else:
                         return f"Error"
                def chase2(turn: int = 0):
                     path2=["L","L","L","R","L","L","R","L","F","L","F","R","F"]
                     if 1 <= turn <= len(path2):
                         return path2[turn-1]
                     if turn == 0:
                         return path2
                     else:
                         return f"Error"