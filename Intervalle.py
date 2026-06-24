class Intervalle:
    def __init__(self, borne_inferieure, borne_superieure):
        if borne_inferieure < borne_superieure:
            self.__borne_inferieure = borne_inferieure
            self.__borne_superieure = borne_superieure
        else:
            self.__borne_inferieure = borne_superieure
            self.__borne_superieure = borne_inferieure

    def __str__(self):
        # return str(self.borne_inferieure) + str(self.borne_superieure)
        return '['+ str(self.__borne_inferieure) + ';' + str(self.__borne_superieure) +']'



    def set_borne_min(self, borne_inferieure):
        if borne_inferieure < self.__borne_superieure:
            self.__borne_inferieure = borne_inferieure
        else:
            print('impossible')

    def set_borne_max(self, borne_superieure):
        if borne_superieure > self.__borne_inferieure:
            self.__borne_superieure = borne_superieure
        else:
            print('impossible')





