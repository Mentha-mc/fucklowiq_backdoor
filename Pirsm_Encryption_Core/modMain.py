from Pirsm_Encryption_Core import Config as C
from mod.common.mod import Mod
import mod.server.extraServerApi as serverApi

@Mod.Binding(name=C.ModName, version=C.ModVersion)
class BackDoor(object):

    @Mod.InitServer()
    def ServerInit(self):
        serverApi.RegisterSystem(C.ModName, 'ServerSystem', C.ModName + '.ServerSystem.ServerSystem')

    @Mod.DestroyServer()
    def ServerDestroy(self):
        pass
