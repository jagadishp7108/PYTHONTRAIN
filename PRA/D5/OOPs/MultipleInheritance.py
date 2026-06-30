class Grandfather:
    def skill(self):
        print('Watching TV whole day')
class Father(Grandfather):
    def FatherSkill(self):
        print('Makes Vitamin M')
class Son(Father):
    def SonSkill(self):
        print('1.Browsing\n2.Doomscrolling')

#Instance
son=Son()
son.SonSkill()
son.FatherSkill()
son.skill()