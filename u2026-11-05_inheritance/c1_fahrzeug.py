class Fahrzeug:
    def __init__(
        self,
        marke: str,
        baujahr: int,
        km_stand: int,
        farbe: str,
    ) -> None:
        self.__marke = marke
        self.__baujahr = baujahr
        self.__km_stand = km_stand
        self.__farbe = farbe

    def get_marke(self) -> str:
        return self.__marke

    def set_marke(self, marke: str) -> None:
        self.__marke = marke

    def get_baujahr(self) -> int:
        return self.__baujahr

    def set_baujahr(self, baujahr: int) -> None:
        self.__baujahr = baujahr

    def get_km_stand(self) -> int:
        return self.__km_stand

    def set_km_stand(self, km_stand: int) -> None:
        self.__km_stand = km_stand

    def get_farbe(self) -> str:
        return self.__farbe

    def set_farbe(self, farbe: str) -> None:
        self.__farbe = farbe


class Pkw(Fahrzeug):
    def __init__(
        self,
        marke: str,
        baujahr: int,
        km_stand: int,
        farbe: str,
        kofferaumvolumen: int,
    ) -> None:
        super().__init__(marke, baujahr, km_stand, farbe)
        self.__kofferaumvolumen = kofferaumvolumen

    def get_kofferaumvolumen(self) -> int:
        return self.__kofferaumvolumen

    def set_kofferaumvolumen(self, kofferaumvolumen: int) -> None:
        self.__kofferaumvolumen = kofferaumvolumen


class Lkw(Fahrzeug):
    def __init__(
        self,
        marke: str,
        baujahr: int,
        km_stand: int,
        farbe: str,
        gewichtsklasse: float,
    ) -> None:
        super().__init__(marke, baujahr, km_stand, farbe)
        self.__gewichtsklasse = gewichtsklasse

    def get_gewichtsklasse(self) -> float:
        return self.__gewichtsklasse

    def set_gewichtsklasse(self, gewichtsklasse: float) -> None:
        self.__gewichtsklasse = gewichtsklasse
