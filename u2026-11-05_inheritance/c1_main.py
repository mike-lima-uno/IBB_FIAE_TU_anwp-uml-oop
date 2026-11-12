from c1_fahrzeug import Lkw, Pkw


def main() -> None:
    pkw = Pkw("Volkswagen", 2022, 18500, "Blau", 380)
    lkw = Lkw("Mercedes-Benz", 2020, 92000, "Weiss", 7.5)

    print(
        f"Pkw: {pkw.get_marke()}, {pkw.get_baujahr()}, "
        f"{pkw.get_km_stand()} km, {pkw.get_farbe()}, "
        f"Kofferraum: {pkw.get_kofferaumvolumen()} l"
    )
    print(
        f"Lkw: {lkw.get_marke()}, {lkw.get_baujahr()}, "
        f"{lkw.get_km_stand()} km, {lkw.get_farbe()}, "
        f"Gewichtsklasse: {lkw.get_gewichtsklasse()} t"
    )

    pkw.set_km_stand(19000)
    print(f"Neuer Pkw-Kilometerstand: {pkw.get_km_stand()} km")


if __name__ == "__main__":
    main()
