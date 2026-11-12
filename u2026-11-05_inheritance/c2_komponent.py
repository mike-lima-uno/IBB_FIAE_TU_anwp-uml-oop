class ITGeraet:
    def __init__(self, hostname: str, ip_adresse: str) -> None:
        self.hostname = hostname
        self.ip_adresse = ip_adresse

    def get_info(self) -> str:
        return f"Hostname: {self.hostname}, IP-Adresse: {self.ip_adresse}"


class Server(ITGeraet):
    def __init__(
        self,
        hostname: str,
        ip_adresse: str,
        cpu_kerne: int,
        ram_gb: int,
        is_virtual: bool,
    ) -> None:
        super().__init__(hostname, ip_adresse)
        self.cpu_kerne = cpu_kerne
        self.ram_gb = ram_gb
        self.is_virtual = is_virtual

    def get_info(self) -> str:
        server_typ = "virtuell" if self.is_virtual else "physisch"
        return (
            f"{super().get_info()}, CPU-Kerne: {self.cpu_kerne}, "
            f"RAM: {self.ram_gb} GB, Typ: {server_typ}"
        )


class Switch(ITGeraet):
    def __init__(
        self,
        hostname: str,
        ip_adresse: str,
        anzahl_ports: int,
        managed: bool,
    ) -> None:
        super().__init__(hostname, ip_adresse)
        self.anzahl_ports = anzahl_ports
        self.managed = managed

    def get_info(self) -> str:
        management = "managed" if self.managed else "unmanaged"
        return (
            f"{super().get_info()}, Ports: {self.anzahl_ports}, "
            f"Verwaltung: {management}"
        )
