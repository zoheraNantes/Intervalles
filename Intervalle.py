class Intervalle:
    def __init__(self, borne_inferieure, borne_superieure):
        # self.__borne_inferieure = min(borne_inferieure, borne_superieure) # fonction min existe
        # self.__borne_ = max(borne_inferieure, borne_superieure) # fonction max existe

        if borne_inferieure < borne_superieure:
            self.__borne_inferieure = borne_inferieure
            self.__borne_superieure = borne_superieure
        else:
            self.__borne_inferieure = borne_superieure
            self.__borne_superieure = borne_inferieure

    def __str__(self):
        # return str(self.borne_inferieure) + str(self.borne_superieure)
        return f"[{self.__borne_inferieure} ; {self.__borne_superieure}]"


    def set_borne_min(self, borne_inferieure):
        if borne_inferieure < self.__borne_superieure:
            self.__borne_inferieure = borne_inferieure
        else:
            print('impossible')

    def set_borne_max(self, borne_superieure):
        if borne_superieure > self.__borne_inferieure:
            self.__borne_superieure = borne_superieure
        else:
            print('ERROR : la valeur ne peut pas etre inférieure à la borne max')


    def get_borne_min(self):
        return self.__borne_inferieure

    def get_borne_max(self):
        return self.__borne_superieure


    def __add__(self, other):
        return Intervalle(
            self.__borne_inferieure + other.__borne_inferieure,
            self.__borne_superieure + other.__borne_superieure
        )

    def intersection(self, other):
        if self.__borne_superieure > other.__borne_inferieure and self.__borne_inferieure < other.__borne_superieure:
            borne_min = max(self.__borne_inferieure, other.__borne_inferieure)
            borne_max = min(self.__borne_superieure, other.__borne_superieure)
            return Intervalle(borne_min, borne_max)
        else:
            print('ERREUR : Pas d\'intersection possible')
        return None

    def union(self, other: Intervalle):
        if (self.__borne_superieure >= other.__borne_inferieure and
                self.__borne_inferieure <= other.__borne_superieure):
            borne_min = min(self.__borne_inferieure, other.__borne_inferieure)
            borne_max = max(self.__borne_superieure, other.__borne_superieure)
            return Intervalle(borne_min, borne_max)
        else:
            print('ERREUR : Pas d\'union possible')
        return None