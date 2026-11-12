from c2_komponent import Server, Switch


def main() -> None:
    server = Server("srv01", "192.168.1.10", 8, 32, True)
    switch = Switch("sw01", "192.168.1.2", 24, True)

    print(server.get_info())
    print(switch.get_info())


if __name__ == "__main__":
    main()
